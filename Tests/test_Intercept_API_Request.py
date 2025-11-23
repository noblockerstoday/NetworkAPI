from playwright.sync_api import Page, expect

def interceptRequest(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6909cc2cf669d6cb0a40b4b9")

def test_InterceptRequest(page : Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", interceptRequest)
    page.get_by_placeholder("email@example.com").fill("faketester1@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Testing1234")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    error_message = (page.locator(".blink_me")).text_content()
    expect(page.locator(".blink_me")).to_have_text("You are not authorize to view this order")
