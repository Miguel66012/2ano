import csv
from pymongo import MongoClient

# conexão (Local ou MongoDB Atlas)
uri ="mongodb://antoniocatini_db_user:HJWeieRXKp9fh09Q@ac-fegwwcf-shard-00-00.liori6f.mongodb.net:27017,ac-fegwwcf-shard-00-01.liori6f.mongodb.net:27017,ac-fegwwcf-shard-00-02.liori6f.mongodb.net:27017/?ssl=true&replicaSet=atlas-8vnl7g-shard-0&authSource=admin"
client = MongoClient(uri)

# Selecionar o banco de dados e a coleção
db = client["geo"]
colecao = db["posicao"]

with open("clientes.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow([
        "id",
        "latitude",
        "longitude",
        "endereco",
        "Data"
    ])

    for item in colecao.find():
        escritor.writerow([
            item.get("id"),
            item.get("latitude"),
            item.get("longitude"),
            item.get("endereco"),
            item.get("data_consulta")
        ])

print("CSV gerado!")

