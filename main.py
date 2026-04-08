from playwright.sync_api import sync_playwright
from config.settings import HEADLESS, PIVOT_DIR
from automation.login import login_to_site
from automation.download_report import download_report
from processing.open_report import open_report
from processing.select_columns import select_columns
from processing.export_excel import export_to_excel
from processing.pivot_builder import build_pivot_tables
from processing.graph_builder import update_history, build_graphs_sheet
from datetime import datetime

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        context = browser.new_context()
        page = context.new_page()

        login_to_site(page)
        saved_file_path = download_report(page)
        print("CSV Report has been downloaded")
        print(f"Downloaded File Path :{saved_file_path}")
        
        df = open_report(saved_file_path)
        
        print(df.head())
        print(df.columns)
        ## Column Processing
        selected_columns = [
            "Serial Number",
            "Gateway Name",
            "Model",
            "Firmware Model",
            "Firmware Version",
            "Offline (24hr)",
            "Total Devices",
            "Offline Devices",
            "Online Devices",
            "Connection Status",
            "Last Online Time",
            "Created At"
        ]
        
        filtered_df = select_columns(df, selected_columns)
        print(filtered_df.head())

        ##New Formatted Excel
        today_str = datetime.now().strftime("%d_%m_%Y")
        output_file = PIVOT_DIR / f"Daily_JSL_Trends_Report_{today_str}.xlsx"
        export_to_excel(filtered_df, output_file)
        ##Pivot insertion... haha
        build_pivot_tables(filtered_df, output_file)
        
        ##STONKS
        history_file = PIVOT_DIR / "daily_history.csv"
        history_df = update_history(filtered_df, history_file)
        build_graphs_sheet(output_file, history_df)
        print(f"Excel file created: {output_file}")
        browser.close()

if __name__ == "__main__":
    main()