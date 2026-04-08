from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Border, Side
from openpyxl.utils import get_column_letter

def export_to_excel(filtered_df, output_path):
    filtered_df.to_excel(output_path, index=False)

    wb = load_workbook(output_path)
    ws = wb.active
    ws.title = "Summary"

    thin = Side(style="thin")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    max_row = ws.max_row
    max_col = ws.max_column

    for row in ws.iter_rows(min_row=1, max_row=max_row, min_col=1, max_col=max_col):
        for cell in row:
            cell.border = border

    ws.auto_filter.ref = ws.dimensions

    for col in range(1, max_col + 1):
        column_letter = get_column_letter(col)
        ws.column_dimensions[column_letter].width = 20

    wb.save(output_path)