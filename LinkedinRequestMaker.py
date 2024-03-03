import sys
from random import randint

from LinkedinCookiesFetcher import fetch_linkedin_cookies
from TorProxyConfiguration import make_request_through_tor


def make_linkedin_request(keywords, location, password, f_TPR, start):
    base_url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
    # Define the parameters
    params = {
        'keywords': keywords,
        'location': location,
        'f_TPR': f_TPR,
        'position': 1,
        'start': start,
        'pageNum': 0
    }
    headers = {
        'authority': 'www.linkedin.com',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,'
                  'application/signed-exchange;v=b3;q=0.9',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.150 Safari/537.36'
    }
    response = make_request_through_tor(base_url, params, password, headers)
    print(response.status_code)
    if response is None:
        return ""
    return response.text
