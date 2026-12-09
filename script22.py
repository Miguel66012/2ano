#este codigo serve para
import requests
from geopy import Nominatim

cep = input(str('digite seu cep:'))
def consultar_cep(cep):
    url=f'https://viacep.com.br/ws/{cep}/json/'
    resposta = requests.get(url)
    dados = resposta.json()
    return dados

dados = consultar_cep(cep)
print(dados)

def agente_endereco(cep):
    dados = consultar_cep(cep)
    if'erro' in dados:
        return'cep não encontrado.'
    rua = dados['logradouro']
    cidade = dados['localidade']
    estado = dados['uf']
    #ibge = dados['ibge']
    cep = dados['cep']
    resposta = f'o cep informado pertence a {rua}, {cidade} - {estado}, {cep}.'
    #resposta = f'{rua},{cidade} - {estado},{cep}.'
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
#        documento = {
#            "endereco": endereco,
#            "latitude": localizacao.latitude,
#            "longitude": localizacao.longitude,
#            "data_consulta": datetime.now()
#        }

#        resultado = colecao.insert_one(documento)
#        print("Documento salvo!")
#        print("ID:", resultado.inserted_id)
    else:
        print("Endereço não encontrado.")

geo(endereco)

