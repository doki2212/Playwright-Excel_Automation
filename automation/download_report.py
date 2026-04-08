#from pathlib import Path
#from playwright.sync_api import Page
from config.settings import CSV_DIR, TIMEOUT
from datetime import datetime,timedelta

def download_report(page):
    page.set_default_timeout(TIMEOUT)
    page.get_by_role("link", name="Gateways List").click()
    ##Download Icon
    page.wait_for_timeout(4000)
    page.locator("button.ant-btn-icon-only").nth(1).click()
    ##Filename Check
    #print(datetime.now().strftime("gateway_list_%d_%m_%Y_%I_%M%p"))
    #print(datetime.now().strftime("gateway_list_%d_%m_%Y_%H_%M"))
    ##Filename Generation
    now = datetime.now()
    possible_names = [
        (now - timedelta(minutes=1)).strftime("gateway_list_%d_%m_%Y_%#I_%M%p"),
        now.strftime("gateway_list_%d_%m_%Y_%#I_%M%p"),
        (now + timedelta(minutes=1)).strftime("gateway_list_%d_%m_%Y_%#I_%M%p"),
        (now + timedelta(minutes=2)).strftime("gateway_list_%d_%m_%Y_%#I_%M%p"),
    ]
    matched_name = None
    print(possible_names)            
    page.wait_for_timeout(30000)
    with page.expect_download() as download_info:
        page.locator("span.ant-badge").click()                  ##Bell icon
        page.wait_for_timeout(4000)
        ## Downloading with the name
        for file_name in possible_names:
            file_button = page.locator(f'button:has-text("{file_name}")')
            if file_button.count() > 0:
                file_button.first.click()
                matched_name = file_name
                break
        else:
            raise Exception("No matching gateway_list file found for current, -1, or +1 minute or +2 minutes.")
        
    
    download = download_info.value
    saved_file_path = CSV_DIR / f"{matched_name}.csv"
    download.save_as(saved_file_path)
    
    return saved_file_path
