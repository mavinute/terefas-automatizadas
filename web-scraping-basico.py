import requests
from bs4 import BeautifulSoup

url = "https://www.example.com/noticias"
resposta = requests.get(url)
soup = BeautifulSoup(resposta.text, "html.parser")

titulos = soup.find_all("h2", class_="titulo-noticia")
for t in titulos:
    print(t.text.strip())