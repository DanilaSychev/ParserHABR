from bs4 import BeautifulSoup
import requests

url = "https://hh.ru/search/vacancy?hhtmFrom=vacancy_search_list&hhtmFromLabel=chip_filter&items_on_page=20&search_field=name&search_field=company_name&search_field=description&enable_snippets=false&hhtmSource=vacancy_search_list&hhtmSourceLabel=vacancy_search_list&L_save_area=true&text=ML+Engineer+AND+NLP&label=with_salary"
response = requests.get(
    url,
    headers={
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_6) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/11.1.2 Safari/605.1.15"
    },
)
print(response)


html_text = requests.get(url).text
soup = BeautifulSoup(html_text, "lxml")
print(soup)
