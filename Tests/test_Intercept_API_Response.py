import pytest
from playwright.sync_api import Page, expect

fakePayloadOrderResponse = {"data": [], "message": "No Orders"}
def intercept_response(route):
    route.fulfill(
        json = fakePayloadOrderResponse
    )

def test_InterceptResponse(page : Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("faketester1@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Testing1234")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    expect(page.locator(".mt-4")).to_be_visible()
