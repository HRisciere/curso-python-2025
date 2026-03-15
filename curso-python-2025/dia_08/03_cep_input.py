import requests

cep = input("Entre com o CEP: ")

url = "https://viacep.com.br/ws/{cep}/json/" # É uma string / Endereço da requisição {ceps} placeholder

resposta = requests.get(url.format(cep=cep))

dados = dict()
if resposta.status_code == 200:
    dados = resposta.json()

for chave, valor in dados.items():
    print(chave, "->", valor)