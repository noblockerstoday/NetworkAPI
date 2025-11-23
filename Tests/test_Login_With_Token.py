from playwright.sync_api import expect, Playwright
from utils.apiBase import APIUtils

def test_sessionStorage(playwright : Playwright):
    # grab token from APIUtils
    api_utils = APIUtils()
    userLogin = api_utils.userLogin(playwright)
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()


    page.add_init_script(f"""localStorage.setItem('token','{userLogin}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()



