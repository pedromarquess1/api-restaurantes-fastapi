from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get("/api/hello")
def helloworld():
    '''
    Endpoint de teste para verificar se a API está funcionando corretamente.
    
    '''
    return {"Hello": "World"}

@app.get("/api/restaurantes/")
def get_restaurantes(restaurante: str = Query(None)):
    '''
    Endpoint para obter informações sobre os restaurantes e seus cardápios.
    
    '''
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'
    response = requests.get(url)

    if response.status_code == 200:
        dados_json = response.json()
        if restaurante is None:
            return {'Dados': dados_json}
        
        dados_restaurantes = []  
        for i in dados_json:
            if i['Company'] == restaurante:
                dados_restaurantes.append({
                    'item': i['Item'],
                    'price': i['price'],
                    'desc': i['description']
                })
        return {'Restaurante': restaurante, 'Cardápio': dados_restaurantes}
    else:
        return {f"Erro": f"{response.status_code} - {response.text}"}