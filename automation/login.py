from config.settings import BASE_URL, DAM_USERNAME, DAM_PASSWORD, TIMEOUT

def login_to_site(page):
    page.set_default_timeout(TIMEOUT)
    page.goto(BASE_URL)

    page.locator("#login-form_username").fill(DAM_USERNAME)
    page.locator("#login-form_password").fill(DAM_PASSWORD)
    page.get_by_role("button", name="Login").click()

    page.wait_for_timeout(5000)