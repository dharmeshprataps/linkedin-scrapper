from selenium import webdriver


def fetch_linkedin_cookies():
    proxy_options = {
        "http_proxy": "http://127.0.0.1:8118",  # Privoxy default HTTP proxy address
        "ssl_proxy": "http://127.0.0.1:8118",  # Privoxy default HTTPS proxy address
    }
    # Set up the ChromeOptions with the proxy configuration
    chrome_options = webdriver.ChromeOptions()
    # Add proxy options to ChromeOptions
    chrome_options.add_argument(f"--proxy-server={proxy_options['http_proxy']}")
    # Create a new WebDriver instance with the configured proxy
    driver = webdriver.Chrome(options=chrome_options)
    # Open LinkedIn Jobs page
    driver.get("https://www.linkedin.com/jobs/search")
    cookies = driver.get_cookies()
    # Close the browser window
    driver.quit()
    # Convert the cookie dictionary to a string for use in HTTP requests
    cookie_string = "; ".join([f"{cookie['name']}={cookie['value']}" for cookie in cookies])
    return cookie_string
