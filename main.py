import requests
from bs4 import BeautifulSoup
import pandas as pd
import datetime

# ---------------- Funções de coleta ---------------- #


def coletar_g1():
    url = "https://g1.globo.com/tecnologia/"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print("Erro ao acessar G1 Tecnologia")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    artigos = soup.find_all("a", class_="feed-post-link")
    noticias = [
        {
            "titulo": a.get_text(strip=True),
            "link": a["href"],
            "data_coleta": datetime.datetime.now().strftime("%H:%M:%S"),
        }
        for a in artigos
    ]
    return noticias


def coletar_canaltech():
    url = "https://canaltech.com.br/"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print("Erro ao acessar Canaltech")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    artigos = soup.find_all("article")
    noticias = []
    for artigo in artigos:
        a_tag = artigo.find("a")
        if a_tag:
            noticias.append(
                {
                    "titulo": a_tag["title"].replace('"', ""),
                    "link": f'https://canaltech.com.br/{a_tag["href"]}',
                    "data_coleta": datetime.datetime.now().strftime("%H:%M:%S"),
                }
            )
    return noticias


def coletar_tecnoblog():
    url = "https://tecnoblog.net/"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print("Erro ao acessar Tecnoblog")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    artigos = soup.find_all("article")
    noticias = []
    for artigo in artigos:
        a_tag = artigo.find("a")
        if a_tag:
            noticias.append(
                {
                    "titulo": (
                        a_tag.find("h2").get_text()
                        if a_tag.find("h2")
                        else a_tag.get_text(strip=True)
                    ),
                    "link": a_tag["href"],
                    "data_coleta": datetime.datetime.now().strftime("%H:%M:%S"),
                }
            )
    return noticias


# ---------------- Função para salvar CSV ---------------- #


def salvar_csv(noticias, arquivo="noticias_tecnologia.csv"):
    if noticias:
        df = pd.DataFrame(noticias)
        df.to_csv(arquivo, index=False, encoding="utf-8")
        print(f"{len(noticias)} notícias salvas em {arquivo}")
    else:
        print("Nenhuma notícia para salvar.")


# ---------------- Menu de seleção ---------------- #


def menu():
    print("Escolha o site para coletar notícias de tecnologia:")
    print("1 - G1 Tecnologia")
    print("2 - Canaltech")
    print("3 - Tecnoblog")
    escolha = input("Digite o número da opção: ")

    if escolha == "1":
        noticias = coletar_g1()
    elif escolha == "2":
        noticias = coletar_canaltech()
    elif escolha == "3":
        noticias = coletar_tecnoblog()
    else:
        print("Opção inválida!")
        return

    salvar_csv(noticias)


# ---------------- Execução principal ---------------- #

if __name__ == "__main__":
    menu()
