# API requests are contained within this utils file
from playwright.sync_api import Playwright

ordersPayload = {"orders": [{"country": "United Kingdom", "productOrderedId": "68a961459320a140fe1ca57a"}]}

class APIUtils:

    def userLogin(self, playwright : Playwright):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/auth/login",
                                 data={"userEmail":"faketester1@gmail.com", "userPassword":"Testing1234"})
        assert response.ok
        print(response.json())
        responseBody = response.json()
        return responseBody ["token"]

    def createOrder(self, playwright : Playwright):
        token = self.userLogin(playwright)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/order/create-order",
                                 data = ordersPayload,
                                 headers={"Authorization":token,
                                          "Content-Type":"application/json",

                                          })
        print(response.json())
        response_body = response.json()
        orderId = response_body["orders"][0]
        return orderId
