
def soma(a:float, b:float, c:float)->float:
    return a + b + c

def media(a:float, b:float, c:0)->float:
    return soma(a,b,c) / 3

# Colocando c:0, ele vira um parâmetro opcional. Parâmetros opcionais são colocados sempre depois dos obrigatórios

a = float(input("Entre com o valor de a: "))
b = float(input("Entre com o valor de b: "))

print("Média:", media(a, b))

# %%
# Opcao usando lista

def soma(valores:list)->float:
    return sum(valores)

def media(valores:list)->float:
    return soma(valores) / len(valores)

# Colocando c:0, ele vira um parâmetro opcional. Parâmetros opcionais são colocados sempre depois dos obrigatórios

a = float(input("Entre com o valor de a: "))
b = float(input("Entre com o valor de b: "))
c = float(input("Entre com o valor de c: "))

print("Média:", media([a, b, c]))

# %%
# Opcao com listas e args

def soma(a:float, b:float, *args)->float:  ## O args é como se eu estivesse falando "Eu tenho 0 ou mais argumentos opcionais que serão atribuídos ao args, args sempre fica no final"
    valores = [a, b] + list(args) # Juntando tudo em uma única lista, converti o args em uma lista
    return valores # Lembrando que eu tenho 2 argumentos obrigatórios, o "a" e o "b"

def media(a:float, b:float, *args)->float:  # Se passar o *args sem o asterisco, eu não estou passando o que a soma espera, porque se não eu estaria passando 1 elemento que é uma tupla (args), ela espera N elementos (*args), então ele abstrai isso para falar que é uma
    return soma(a, b, *args) / (len(args)+2)

# Colocando c:0, ele vira um parâmetro opcional. Parâmetros opcionais são colocados sempre depois dos obrigatórios

a = float(input("Entre com o valor de a: "))
b = float(input("Entre com o valor de b: "))
c = float(input("Entre com o valor de c: ")) # Só alterei aqui e em baixo, na chamada da função, pois c é opcional e ele está em args
d = float(input("Entre com o valor de d: "))
e = float(input("Entre com o valor de e: "))

print("Média:", media(a,b,c,d,e))

# %%

a = [1,2,3]
b = [4,5,6]
a + b