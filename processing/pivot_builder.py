import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Border, Side, Font

def build_pivot_tables(filtered_df, output_path):
    filtered_df = filtered_df.copy()

    wb = load_workbook(output_path)

    if "Pivot data" in wb.sheetnames:
        del wb["Pivot data"]

    ws = wb.create_sheet("Pivot data")

    thin = Side(style="thin")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    bold_font = Font(bold=True)

    # Pivot 1
    pivot_1 = (
        filtered_df.groupby("Model")
        .size()
        .reset_index(name="Count of Model")
        .sort_values("Model")
    )

    pivot_1.columns = ["Row Labels", "Count of Model"]

    ws["A1"] = "Row Labels"
    ws["B1"] = "Count of Model"

    ws["A1"].font = bold_font
    ws["B1"].font = bold_font
    ws["A1"].border = border
    ws["B1"].border = border

    for row_idx, row in enumerate(pivot_1.itertuples(index=False), start=2):
        ws.cell(row=row_idx, column=1, value=row[0])
        ws.cell(row=row_idx, column=2, value=row[1])

        ws.cell(row=row_idx, column=1).border = border
        ws.cell(row=row_idx, column=2).border = border

    grand_total_row = len(pivot_1) + 2
    grand_total_value = pivot_1["Count of Model"].sum()

    ws.cell(row=grand_total_row, column=1, value="Grand Total")
    ws.cell(row=grand_total_row, column=2, value=grand_total_value)

    ws.cell(row=grand_total_row, column=1).font = bold_font
    ws.cell(row=grand_total_row, column=2).font = bold_font
    ws.cell(row=grand_total_row, column=1).border = border
    ws.cell(row=grand_total_row, column=2).border = border

    # Pivot 2
    filtered_df["Offline (24hr)"] = pd.to_numeric(filtered_df["Offline (24hr)"], errors="coerce").fillna(0)
    filtered_df["Total Devices"] = pd.to_numeric(filtered_df["Total Devices"], errors="coerce").fillna(0)

    pivot_2 = (
        filtered_df.groupby("Model", dropna=False)[["Offline (24hr)", "Total Devices"]]
        .sum()
        .reset_index()
        .sort_values("Model")
    )

    pivot_2.columns = ["Row Labels", "Sum of Offline (24hr)", "Sum of Total Devices"]

    ws["D1"] = "Connection Status"
    ws["E1"] = "(All)"
    ws["D1"].font = bold_font
    ws["E1"].font = bold_font
    ws["D1"].border = border
    ws["E1"].border = border

    ws["D3"] = "Row Labels"
    ws["E3"] = "Sum of Offline (24hr)"
    ws["F3"] = "Sum of Total Devices"

    for cell in ["D3", "E3", "F3"]:
        ws[cell].font = bold_font
        ws[cell].border = border

    for row_idx, row in enumerate(pivot_2.itertuples(index=False), start=4):
        ws.cell(row=row_idx, column=4, value=row[0])
        ws.cell(row=row_idx, column=5, value=row[1])
        ws.cell(row=row_idx, column=6, value=row[2])

        ws.cell(row=row_idx, column=4).border = border
        ws.cell(row=row_idx, column=5).border = border
        ws.cell(row=row_idx, column=6).border = border

    pivot_2_total_row = len(pivot_2) + 4
    grand_total_offline = pivot_2["Sum of Offline (24hr)"].sum()
    grand_total_devices = pivot_2["Sum of Total Devices"].sum()

    ws.cell(row=pivot_2_total_row, column=4, value="Grand Total")
    ws.cell(row=pivot_2_total_row, column=5, value=grand_total_offline)
    ws.cell(row=pivot_2_total_row, column=6, value=grand_total_devices)

    ws.cell(row=pivot_2_total_row, column=4).font = bold_font
    ws.cell(row=pivot_2_total_row, column=5).font = bold_font
    ws.cell(row=pivot_2_total_row, column=6).font = bold_font

    ws.cell(row=pivot_2_total_row, column=4).border = border
    ws.cell(row=pivot_2_total_row, column=5).border = border
    ws.cell(row=pivot_2_total_row, column=6).border = border

    wb.save(output_path)