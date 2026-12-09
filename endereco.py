import requests
from geopy.geocoders import Nominatim
from pymongo import MongoClient
from datetime import datetime

# conexão (Local ou MongoDB Atlas)
uri ="mongodb://antoniocatini_db_user:HJWeieRXKp9fh09Q@ac-fegwwcf-shard-00-00.liori6f.mongodb.net:27017,ac-fegwwcf-shard-00-01.liori6f.mongodb.net:27017,ac-fegwwcf-shard-00-02.liori6f.mongodb.net:27017/?ssl=true&replicaSet=atlas-8vnl7g-shard-0&authSource=admin"
client = MongoClient(uri)

# Selecionar o banco de dados e a coleção
db = client["geo"]
colecao = db["posicao"]

cep = input(str('Informe o CEP que deseja consultar: '))


def consultar_cep(cep):
    url= f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url)
    dados = resposta.json()
    return dados

dados = consultar_cep(cep)
print(dados)


def agente_endereco(cep):
   dados = consultar_cep(cep)
   if "erro" in dados:
       return "CEP não encontrado."
   rua = dados["logradouro"]
   cidade = dados["localidade"]
   estado = dados["uf"]
   #ibge = dados["ibge"]
   cep = dados["cep"]
   #resposta = f"O CEP informado pertence a {rua}, {cidade} - {estado}, {cep}."
   resposta = f"{rua}, {cidade} - {estado}, {cep}."
   return resposta

endereco=(agente_endereco(cep))
print(endereco)

def geo(endereco):
    #Defina um user_agent único para o seu aplicativo
    geolocator = Nominatim(user_agent="meu_app_python_geo")
    localizacao = geolocator.geocode(endereco)
    if localizacao:
        print(f"Latitude: {localizacao.latitude}")
        print(f"Longitude: {localizacao.longitude}")
        documento = {
            "endereco": endereco,
            "latitude": localizacao.latitude,
            "longitude": localizacao.longitude,
            "data_consulta": datetime.now()
        }

        resultado = colecao.insert_one(documento)
        print("Documento salvo!")
        print("ID:", resultado.inserted_id)
    else:
        print("Endereço não encontrado.")

geo(endereco)
print("Conectado e documento inserido com sucesso!")
