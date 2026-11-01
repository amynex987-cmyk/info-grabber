import requests
from bs4 import BeautifulSoup as bs

url = 'http://localhost'

qrl = requests.get(url)
soup = bs(qrl.text, 'html.parser')

print(f'{soup.text}')