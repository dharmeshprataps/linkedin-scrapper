import random
import time

from bs4 import BeautifulSoup

import TorIpChange
import TorProxyConfiguration
from LinkedinRequestMaker import make_linkedin_request
import pandas as pd


def extract_job_information(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    job_listings = []
    for job_card in soup.find_all('div', class_='base-search-card--link'):
        job_title = extract_text('h3', 'base-search-card__title', job_card)
        company = extract_text('h4', 'base-search-card__subtitle', job_card)
        location = extract_text('span', 'job-search-card__location', job_card)
        benefits = extract_text('div', 'result-benefits__text', job_card)
        post_date = extract_text('time', 'job-search-card__listdate--new', job_card)
        link = job_card.find('a')['href']

        job_info = {
            'title': job_title,
            'company': company,
            'location': location,
            'benefits': benefits,
            'post_date': post_date,
            'link': link
        }
        job_listings.append(job_info)
    return job_listings


def extract_text(element_type, element_class, soup):
    element = soup.find(element_type, class_=element_class)
    return element.get_text(strip=True) if element else None


keywords = ["SDE", "Marketing associate", "Sales associate", "Data Analyst", "Financial Analyst"]

if __name__ == '__main__':
    TorProxyConfiguration.change_tor_ip_address("HellO@WorlD")
    for i in range(1, 1000):
        if i % 34 == 0:
            time.sleep(120)
        if i % 10 == 0:
            print("Changing Ip Config:")
            TorProxyConfiguration.change_tor_ip_address("HellO@WorlD")
            time.sleep(random.randint(5, 8))
        html_content = make_linkedin_request(f_TPR=86400, keywords=keywords[(i // 3) % 5], password='HellO@WorlD',
                                             start=(i * 25) % 200,
                                             location="India")
        if html_content == "":
            print("Result failed for ", keywords[(i // 3) % 5])
            continue
        job_listing = extract_job_information(html_content)
        if len(job_listing) == 0:
            print(i, "-> Result failed for ", keywords[(i // 3) % 5])
            continue
        # for job in job_listing:
        #     print(f"Job Title: {job['title']}")
        df = pd.DataFrame(job_listing)
        excel_file_path = f'./output5/jobs_data_{keywords[(i // 3) % 5]}_{i}.xlsx'
        df.to_excel(excel_file_path, index=False)
        print(i, "\n")
        time.sleep(random.randint(2, 10))
