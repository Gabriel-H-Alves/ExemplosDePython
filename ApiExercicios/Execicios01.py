#Exemplo de consumo de API sem conexão com banco de dados
# import requests
import json
# URL de uma API pública de curiosidades sobre números
url = "http://number-trivia.com/random/trivia"

print(f"Fazendo uma requisição para a URL :{url}")

#O método get() faz a requisição
response = requests.get(url)

#Verificando se a requisição foi bem sucedida (HTTP Status Code 200)
if response.status_code == 200:
    print("Sucesso! A resposta da API chegou.")
    #response.json() converte a resposta JSOn em um dicionário Python
    dados = response.json()
    
    print("\n ---DADOS RECEBIDOS---")
    print(f"Texto: {dados['text']}")
    print(f"Número : {dados['number']}")
    print(f"Tipo : {dados['type']}")
    print("\n--------------------------")
    
else:
    print(f"ops! Algo deu errado. Código de Status :{response.status_code}")