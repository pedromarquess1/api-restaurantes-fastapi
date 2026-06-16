import requests
import json

url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'
response = requests.get(url)

if response.status_code == 200:
    dados_json = response.json()
    dados_restaurantes = {}  

    for i in dados_json:
        nome = i['Company']

        if nome not in dados_restaurantes:
            dados_restaurantes[nome] = []
        
        dados_restaurantes[nome].append({
            'item': i['Item'],
            'price': i['price'],
            'desc': i['description']
        })
else:
    print(f'Erro: {response.status_code}')

for nome, dados in dados_restaurantes.items():
    nome_arquivo = f'{nome}.json'
    with open(nome_arquivo, 'w') as arquivo_restaurante:
        json.dump(dados, arquivo_restaurante, indent=4)