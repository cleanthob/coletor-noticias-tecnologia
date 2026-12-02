# Coletor de Notícias de Tecnologia

Script desenvolvido em Python para coletar notícias de tecnologia de diferentes portais, extrair títulos, links e horários de coleta e exportar os resultados para arquivos CSV.

## Sobre o projeto

O Coletor de Notícias de Tecnologia automatiza a busca por notícias em portais especializados, centralizando informações em um único arquivo.

A aplicação utiliza técnicas de web scraping com Requests e BeautifulSoup para acessar páginas, interpretar o HTML e extrair informações dos artigos publicados.

Os dados coletados são organizados utilizando Pandas e exportados em formato CSV, facilitando consultas e análises posteriores.

## Fontes de notícias

O projeto permite selecionar entre três portais:

- **G1 Tecnologia:** coleta notícias da seção de tecnologia.
- **Canaltech:** coleta títulos e links dos artigos disponíveis no portal.
- **Tecnoblog:** coleta notícias e informações dos artigos publicados.

## Funcionalidades

- Coleta automatizada de notícias.
- Seleção do portal de origem pelo terminal.
- Extração de títulos das notícias.
- Extração dos links dos artigos.
- Registro do horário da coleta.
- Organização dos dados utilizando Pandas.
- Exportação dos resultados para CSV.
- Tratamento básico de erros de conexão e páginas indisponíveis.
- Identificação de situações sem notícias disponíveis.

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal |
| Requests | Requisições HTTP |
| BeautifulSoup | Extração e interpretação de HTML |
| Pandas | Organização dos dados |
| Datetime | Registro do horário da coleta |

## Estrutura do projeto

```text
coletor-noticias-tecnologia/
└── main.py
```

## Como executar o projeto

### Pré-requisitos

- Python 3.8 ou superior.
- pip.
- Conexão com a internet.

### 1. Clone o repositório

```bash
git clone https://github.com/cleanthob/coletor-noticias-tecnologia.git
```

### 2. Acesse a pasta

```bash
cd coletor-noticias-tecnologia
```

### 3. Instale as dependências

```bash
pip install requests beautifulsoup4 pandas
```

### 4. Execute o coletor

```bash
python main.py
```

## Utilização

Após executar o programa, será apresentado um menu para selecionar a fonte das notícias:

```text
Escolha o site para coletar notícias de tecnologia:

1 - G1 Tecnologia
2 - Canaltech
3 - Tecnoblog

Digite o número da opção:
```

Escolha uma das opções disponíveis para iniciar a coleta.

Os dados serão salvos no arquivo:

```text
noticias_tecnologia.csv
```

## Estrutura dos dados

O arquivo CSV gerado contém as seguintes colunas:

| Campo | Descrição |
|---|---|
| `titulo` | Título da notícia |
| `link` | Endereço da notícia original |
| `data_coleta` | Horário em que a notícia foi coletada |

## Objetivo

Projeto desenvolvido para praticar Python, web scraping, extração de informações de páginas web, tratamento de dados e automação de coleta de informações.

---

Desenvolvido por **Cleantho Beltrão**.

[GitHub](https://github.com/cleanthob) · [LinkedIn](https://www.linkedin.com/in/cleantho-beltrao/)
