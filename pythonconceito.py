nome = "Franklin"
#Consigo veririficar oque dentro de uma variavel usando print
print(nome)
#posso decaclarar varias variaveis em uma linha
n1=n2=n3=0.0

#Variaveis de tipos diferentes
nome,idade = "Franklin",65
estado = True

#Tipos de daddos são classificações
#consigo visualizar os tipos de dados usando a função type()
#Para copiar uma instrução para baixo uso o Alt + Shif e seta para baixo
print(type(nome))
print(type(idade))
print(type(estado))

#Usados para fazer contas * /-/+/
a=5
b=5
print(a + b)
#posso fazer a função imput
x = int(input("Digite um numero"))
y =  int(input("Digite o segundo numero"))
z =x + y
print(z)

# == igual a
#!= Diferente de !=
#> Maior que >
#Menor que <
#Maior ou igual a >=
#Menor ou igual a <=
a = 5
b= 6
a==5
a<=b

n1 = int(input("Digite um numero"))
n2 = int((input("Digite o segundo numero")))
n1==n2

#Os principais são And e or,not
idade = 15
altura = 1.70

resultado = (idade>= 18) and (altura >= 1.70)
msg = "Pode participar do evento?"  +str(resultado)
print(msg)

#Exemplo agora or se umas delas for a ja vai para True
porta ="f"
janela = "f"
alarme = (porta == a) or (janela==b)
print("Alarme disparado "+(str(alarme)))

#Exemplo com opoerador not
tem_dinheiro = False
msg ="Tem dinheiro " + str(tem_dinheiro)
print(msg)

nota1 = nota2 = 0.0
media = 0.0
n1 = float(input("Digite a primeira nota"))
n2 = float(input("Digite a segunda nota"))
#Calcular a media aritmetica das notas
media =(n1 + n2)/2

if (media>= 7):
  print("Aprovado")
elif (media <=7):
  print("Reprovado")
else:
  print("Nenhuma das opçoes")
print("Sua media é "+ str(media))

#Sintaxe
#print(objetos e argumentos)
mensagem = "Função print()"
print(mensagem)
print("Aula de python")
nome = "Franklin"
print("Franklin " + nome)
nome = input("Digite seu nome ")
print("Ola " + nome)

#Quero reptir uma estrutura de reptição de 1 a 10
a=1
Nome = None
while (a <=5):
  print(a)
  a=a+1
#Laço de repetição infinito
while True :
  Nome = input("Digite seu nome para parar")
  if Nome == "x" and "X":
    print("Foi colocado x")
    break
  else:
   print(f"Bem Vindo " + Nome)
print("Até logo")

#Laço For
frutas = ["Laranja","Pessego","Mamao"]
for repetição in frutas :
  print(repetição)

#Laço For
frutas = ["Laranja","Pessego","Mamao"]
for repetição in frutas :
  print(repetição)

#u sando a função range
for numero in range(10):
  print("Nome")
  
  #Numeros aleatorios
import random
valor = random.randint(1,20)
print(valor)

#Lista representa uma sequencia de valores dentro da memoria
notas= [5,4,6,9,5]
print(notas)
n1=[4,5,6,4,6,5]
n2=[2,4,5,6,5,4]
valores = n1 + n2
print(valores)

#quando quero acessar o ultimo valor da da lista coloco -1
print(valores[-1])

#Quero um novo valor a uma lista na posição 0
valores[0]= 9
print(valores)
#Quero saber quantos elementos tenho dentro de uma lista
print(len(valores))
#Quero todos os valores da minha lista em ordem crescente
print(sorted(valores))
#Quero somar os valores da lista
print(sum(valores))
print(min(valores))
print(max(valores))

#Quero inserir um valor a lista
valores.append(15)
print(valores)

#Quero tirar o valor da lista
valores.pop
print(valores)

for lista in valores :
  print(lista)
  
  #Diferença é elas são imutaveis
tupla =(22,33,55,44)
print = tupla

import math
#Funçoes internas ou buintin
valores= [22,15,6,45,48]
print(max(valores))
print(min(valores))

#Quero calcular a raiz quadrada
import math
raiz_quadrada = math.sqrt(x)
print(math.floor(raiz_quadrada))

#Dicionarios
elemento = {
    "z": 3,
    'nome':"Litio",
    'grupo':"Metais Alcalinos",
    'densidade':0.534
}
print(f"Elemento:{elemento['nome']}")
print(f"Elemento:{elemento['densidade']}")

#Saber quantos items tem dentro do dicionario
print(len(elemento))

#Atualizar uma entrada
elemento['grupo'] = "Alcalina"
print(elemento)

#Quero adicionar um valor a uma dicionario
elemento ['periodo'] =1
print(elemento)

#Quero remover o item de uma diocionario
del elemento ['periodo']
print(elemento)

#Quero apagar todo conteudo do diocionário é apagado
elemento.clear()
print(elemento)

#quero apagar o dicionario
del elemento
print(elemento)

#Funçoes em bython é um bloco de códiogo que executa uma determinada tarefa
def mensagem():
  print("Franklin")
  print("Curso completo de python")
#Agora eu chamo a função
mensagem()

#Função que recebi um argumento
def soma(numero1,numero2):
  print(numero1 + numero2)
#Chamei a função
soma(5,4)

#Quero uma função com retorno
def mult(x,y):
  return x * y
a = 5
b = 5
c = mult(a,b)
print(c)

#Escopo local e global
var_global = "Curso completo de Pytnhon"
def escreve_texto():
  print("Variavel Global" + var_global)
  print("Variavel Local" + var_global)

if __name__ == "__main__":
  print("Executar a função escreve texto()")
  escreve_texto()
  print("Tentar acessar as variaveis")

while True:
    try:
        n1 = int(input("Digite um número: "))
        n2 = int(input("Digite o segundo número: "))
        r = round(n1 / n2, 2)
    except ValueError:
        print("Erro: digite apenas números inteiros!")
        continue  # volta para pedir os números de novo
    except ZeroDivisionError:
        print("Erro: não é possível dividir por zero!")
        continue
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
        continue
    else:
        print(f"Resultado: {r}")
        break  # sai do loop se deu tudo certo

#conceito de classes e objetos
class Veiculo:
    def __init__(self, fabricante, modelo):
        self.fabricante = fabricante  # sem __
        self.modelo = modelo
        self.num_registro = None

    def movimentar(self):
        print("Sou um veículo e me desloco")

    def parar(self):
        print("Para o veículo")


if __name__ == "__main__":
    meu_veiculo = Veiculo("GM", "Cadillac Escalade")
    meu_veiculo.parar()
    print(meu_veiculo.fabricante)
#Getter torna os atributos em privados ou emcapsulados
class Veiculo:
    def __init__(self, fabricante, modelo):
        self.__fabricante = fabricante
        self.__modelo = modelo
        self.num_registro = None

    def movimentar(self):
        print("Sou um veículo e me desloco")

    def parar(self):
        print("Para o veículo")

    def get_fabricante(self):
        return self.__fabricante

    def get_modelo(self):
        return self.__modelo


if __name__ == "__main__":
    meu_veiculo = Veiculo("GM", "Cadillac Escalade")
    print(meu_veiculo.get_fabricante())  # Acessa via getter
    
    