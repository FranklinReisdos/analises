#importar as blibliotecas
import pandas as pd
from google.colab import files #importando a blioblioteca

#Fazendo o updalood .xlsx
upload = files.upload()

#Ler o arquivo xls que foi carregado

for filename in upload.keys():
  df = pd.read_excel(filename)

print("Dados originais")
df.head()

#Filtrar as vendas realizadas em 2019
vendas2019 = df[df['DataEmissao'].dt.year == 2019]
print("Vendas realizadas em 2019")
vendas2019

#Calcular a receita total para cada venda
df['Receita']= df['QtdItens'] * df['ValorUnitario']
df

# Encontrar o produto que teve a maior receita
# .loc --> localiza valores dentro da coluna
# .idmax --> identifica os amiores valores das colunas paremetrizadas
maior_receita_produto = df.loc[df['Receita'].idxmax()]
print('Produto com maior receita')
maior_receita_produto[['cdProduto','Grupo Produto','Linha Produto','Receita']]

#Listar as 5 melhores vendas,maior valor de vendas
melhores_vendas = df.nlargest(5,'Receita') #nlargest retorna o maior para o menor
print('As 5 melhores vendas')
melhores_vendas[['Linha Produto','cdProduto','Receita']]

# Corrigindo a extração do mês e calculando a média de vendas por mês
df['Mes'] = df['DataEmissao'].dt.month  # Extraindo o mês da coluna 'DataEmissao'
media_vendas_por_mes = df.groupby('Mes')['Receita'].mean().reset_index()  # Calculando a média das vendas por mês
media_vendas_por_mes.rename(columns={'Receita': 'Media Receita'}, inplace=True)  # Renomeando a coluna de Receita para Media Receita

# Exibindo o resultado
print("Média de vendas por mês")
print(media_vendas_por_mes)

import pandas as pd

# Criando um DataFrame com 10 linhas e 10 colunas para funcionários
data = {
    'ID': range(1, 11),
    'Nome': [f'Funcionario {i}' for i in range(1, 11)],
    'Idade': [25 + i for i in range(10)],
    'Cargo': ['Analista', 'Desenvolvedor', 'Gerente', 'Coordenador', 'Supervisor',
              'Analista', 'Desenvolvedor', 'Gerente', 'Coordenador', 'Supervisor'],
    'Salario': [3000 + (i * 500) for i in range(10)],
    'Departamento': ['TI', 'RH', 'Financeiro', 'Marketing', 'Comercial',
                     'TI', 'RH', 'Financeiro', 'Marketing', 'Comercial'],
    'DataAdmissao': ['2020-01-15', '2019-03-22', '2018-06-30', '2021-07-01',
                     '2020-11-05', '2019-01-20', '2021-02-15', '2020-09-10',
                     '2018-05-17', '2021-03-01'],
    'Email': [f'func{i}@empresa.com' for i in range(1, 11)],
    'Telefone': [f'1234-567{i}' for i in range(1, 11)],
    'Status': ['Ativo'] * 10
}

# Criando o DataFrame
df_funcionarios = pd.DataFrame(data)

# Salvando como arquivo Excel
df_funcionarios.to_excel("funcionarios.xlsx", index=False)

print("Arquivo 'funcionarios.xlsx' criado com sucesso!")