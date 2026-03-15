# %%
# Eu tenho 2 parâmetros obrigatórios, o terceiro são os impostos de outras localidades, eu não tenho como colocar todos os impostos das outras localidades como obrigatórios
# *args < Pegava um conjunto indefinido de elementos e atribuia a *args, tudo isso virava uma lista ou uma tupla
# **kwargs < No lugar de ser uma lista ou tupla, ele é um dicionário, é como se eu tivesse argumentos nomeados, que eu posso adicionar no momento em que eu vou invocar chave/valor

def calc_imposto(preco:float, tx_base:float, **kwargs):
    imposto = preco * tx_base

    for i in kwargs:
        print(i, kwargs[i])
        imposto += preco * kwargs[i]
    
    return imposto

# %%

calc_imposto(100, 0.03) # imposto sem utilizar o kwargs
calc_imposto(100, 0.03, municipio=0.01, estadual=0.005, nacional=0.001) # Utilizando kwargs, adicionando parâmetros nomeados de forma indefinida, de tamanho indefinido, dentro de uma função

# %%
# Funciona da mesma maneira da função acima
impostos_gerais = {
    "municipio": 0.01,
    "estadual": 0.005,
    "nacional": 0.001
}

calc_imposto(100, 0.03, **impostos_gerais) # Se não colocar os asteriscos, a função vai entender que é apenas 1 coisa, 
# então eu coloco os asteriscos para expandir o dicionário

calc_imposto(100, 0.03, **impostos_gerais, internacional=0.00001) # Isso também funciona, é como se o dicionário,
# abrisse para poder colocar o internacional, por causa dos asteriscos

