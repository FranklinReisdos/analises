#Projeto Manipulando dados jason

#jason --> JavasScript Objet Notation é um formato baseado em chave valor
#Inportando as bliotecas necessárias
from pyspark.sql import SparkSession
from pyspark.sql.functions import split, length, concat_ws, upper
import requests  # Biblioteca correta para fazer requisições HTTP
import json
#Criando uma sessão do Spark
spark = SparkSession.builder.appName("Analise do Json").getOrCreate()

#Url do Jason publico
url_json = "https://jsonplaceholder.typicode.com/users"

#Fazendo o dowload do json
response = requests.get(url_json)
data = response.json()

#Convertendo o jason em um pyspark
df = spark.read.json(spark.sparkContext.parallelize([json.dumps(data)]))

#Ler o json
print ("Leitura do json")
df.show()
#Contar quantas linhas tem
total_usuarios=df.count()
print(f"Total de usuarios : {total_usuarios}")


from pyspark.sql.functions import col

df.select("name", col("address.city")).show()

from pyspark.sql.functions import col

df.select("name", col("address.street")).show()

print("Contando o número de usuários por cidade")

usuarios_por_cidade = df.groupBy(col("address.city")).count().orderBy("count", ascending=False)

usuarios_por_cidade.show()

from pyspark.sql.functions import split, col

print("Extraindo domínios do Email")

# Extrai o domínio do email (parte após o "@")
df_email = df.withColumn("email_domain", split(col("email"), "@").getItem(1))

# Agrupa por domínio e conta quantos usuários por domínio
df_email.groupBy("email_domain").count().orderBy("count", ascending=False).show()

#######
from pyspark.sql.functions import length

print("Analisando o comprimento das colunas name:")

df.select("name", length("name").alias("name_length")) \
  .orderBy("name_length", ascending=False) \
  .show()

######
from pyspark.sql.functions import concat_ws, col

print("Criando coluna de coordenadas")

df_geo = df.withColumn("coordinates",concat_ws(", ", col("address.geo.lat"), col("address.geo.lng"))
)

df_geo.select("name", "coordinates").show()
######
from pyspark.sql.functions import upper, col

print("Transformando nomes em maiúsculas")

df_upper = df.withColumn("name_upper", upper(col("name")))

df_upper.select("name", "name_upper").show()

#Queri saber qual empresa a pessoa trabalha
print("Filtrando na empresa X")
df.filter(df["company.name"]=="Robel-Corkery").select("name","company.name").show()

# Criando uma lista de dados
data = [
    ("Alice", 34, 2, 1, "F"),
    ("Bob", 45, 2, 1, "M"),
    ("Cadu", 29, 5, 1, "M"),
    ("João", 34, 2, 3, "M"),
    ("Maria", 30, 3, 2, "F")
]

# Definindo os nomes das colunas
columns = ["Nome", "Idade", "Tempodecasa", "Turno", "Sexo"]

# Criando o DataFrame
df = spark.createDataFrame(data, columns)
spark.conf.set("spark.sql.repl.eagerEval.enabled", True)

# Mostrando o DataFrame
df

print("Contando o número de pessoas por turno")

por_turno = df.groupBy("Turno").count().orderBy("count", ascending=False)

por_turno

print("Mais de 2 anos de casa")
#Realizando um filtro de pessoas acima de 30 anos
df_maisvelho = df.filter(df.Tempodecasa>2)
df_maisvelho

print("Quais as   colunas do dataframe")
df.columns

print("Apenas Nome e idade")
df.select("Nome","Idade")

#Ocultei a tabela tempo de casa
print("Ocultando tabelas ")
df4=df.drop('Tempodecasa','Sexo')
