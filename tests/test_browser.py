
import json
import time

from pages.home_page import HomePage

def test_homepage_network_diagnostic(driver):
    home = HomePage(driver)
    home.load_homepage()

    # Wait for dynamic content
    time.sleep(10)

    print("\n========== 1. CHROME VERSION ==========")

    capabilities = driver.capabilities

    print("Browser:", capabilities.get("browserName"))
    print("Version:", capabilities.get("browserVersion"))

    chrome_info = capabilities.get("chrome", {})
    print("ChromeDriver:", chrome_info.get("chromedriverVersion"))

    print("\n========== 2. JAVASCRIPT CONSOLE ERRORS ==========")

    browser_logs = driver.get_log("browser")

    for log in browser_logs:
        if log["level"] in ["SEVERE", "WARNING"]:
            print("Level:", log["level"])
            print("Message:", log["message"])
            print("--------------------------")

    print("\n========== 3. NETWORK REQUESTS ==========")

    performance_logs = driver.get_log("performance")

    request_urls = {}

    for entry in performance_logs:
        message = json.loads(entry["message"])["message"]
        method = message["method"]
        params = message.get("params", {})

        if method == "Network.requestWillBeSent":
            request_id = params.get("requestId")
            request_urls[request_id] = params.get(
                "request", {}
            ).get("url")

        elif method == "Network.loadingFailed":
            request_id = params.get("requestId")

            print("FAILED REQUEST:")
            print("URL:", request_urls.get(request_id))
            print("Error:", params.get("errorText"))
            print("Blocked:", params.get("blockedReason"))
            print("--------------------------")

        elif method == "Network.responseReceived":
            response = params.get("response", {})
            status = response.get("status", 0)

            if status >= 400:
                print("HTTP ERROR:", status)
                print("URL:", response.get("url"))
                print("--------------------------")

    print("\n========== DIAGNOSTICS COMPLETED ==========")

