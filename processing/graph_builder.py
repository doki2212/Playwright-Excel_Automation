import pandas as pd
from datetime import datetime
from openpyxl import load_workbook
from openpyxl.chart import LineChart, Reference


def update_history(filtered_df, history_file):
    df = filtered_df.copy()

    df["Offline (24hr)"] = pd.to_numeric(df["Offline (24hr)"], errors="coerce").fillna(0)
    df["Total Devices"] = pd.to_numeric(df["Total Devices"], errors="coerce").fillna(0)

    today_str = datetime.now().strftime("%d_%m_%Y")

    today_data = pd.DataFrame([{
        "Date": today_str,
        "Sum of Offline (24hr)": df["Offline (24hr)"].sum(),
        "Sum of Total Devices": df["Total Devices"].sum(),
    }])

    if history_file.exists():
        history_df = pd.read_csv(history_file)
        history_df = history_df[history_df["Date"] != today_str]
        history_df = pd.concat([history_df, today_data], ignore_index=True)
    else:
        history_df = today_data

    history_df["Date_dt"] = pd.to_datetime(history_df["Date"], format="%d_%m_%Y")
    history_df = history_df.sort_values("Date_dt").drop(columns=["Date_dt"])

    history_df.to_csv(history_file, index=False)
    return history_df


def build_graphs_sheet(output_file, history_df):
    wb = load_workbook(output_file)

    if "Graphs" in wb.sheetnames:
        del wb["Graphs"]

    ws = wb.create_sheet("Graphs")

    # Write history data
    ws["A1"] = "Date"
    ws["B1"] = "Sum of Offline (24hr)"
    ws["C1"] = "Sum of Total Devices"

    for idx, row in enumerate(history_df.itertuples(index=False), start=2):
        ws.cell(row=idx, column=1, value=row[0])
        ws.cell(row=idx, column=2, value=row[1])
        ws.cell(row=idx, column=3, value=row[2])

    max_row = ws.max_row

    cats = Reference(ws, min_col=1, min_row=2, max_row=max_row)
    
    # Graph 1
    chart1 = LineChart()
    chart1.title = "Offline (24hr) Trend"
    chart1.y_axis.title = "Count"
    chart1.x_axis.title = "Date"

    data1 = Reference(ws, min_col=2, min_row=1, max_row=max_row)
    #cats = Reference(ws, min_col=1, min_row=2, max_row=max_row)

    chart1.add_data(data1, titles_from_data=True)
    chart1.set_categories(cats)
    chart1.height = 8
    chart1.width = 16

    ws.add_chart(chart1, "E2")

    # Graph 2
    chart2 = LineChart()
    chart2.title = "Total Devices Trend"
    chart2.y_axis.title = "Count"
    chart2.x_axis.title = "Date"

    data2 = Reference(ws, min_col=3, min_row=1, max_row=max_row)

    chart2.add_data(data2, titles_from_data=True)
    chart2.set_categories(cats)
    chart2.height = 8
    chart2.width = 16

    ws.add_chart(chart2, "E20")

    wb.save(output_file)