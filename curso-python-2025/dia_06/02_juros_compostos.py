# %%

def juros_compostos(aporte:int, taxa:float, anos:int)->float: # Colocamos os tipos para melhor legibilidade, type hint. Isso NÃO FORÇA, é apenas uma dica
    """juros_compostos, serve para calcular o retorno financeiro a partir de um aporte. 
Deve-se considerar o valor, a taxa de juros atual e o tempo (em anos) para cálculo do valor a ser retornado.
    
aporte:
    um número inteiro, que represente o valor em R$

taxa:
    um número float entre 0 e 1 que represente o valor da taxa de juros

anos:
    um número inteiro >= 1 que representa o tempo que o investimento terá liquidez    
    """
    return aporte * (1 + taxa) ** anos

# %%

juros_compostos(aporte = 1000, taxa = 0.13, anos = 4) # < Melhor fazer assim, questão de boas práticas

# juros_compostos(1000, 0.13, 4)  << Assim funciona também, mas não é uma boa prática

# %%
# Quero documentar a funcao
#Doc String, é uma documentação que é adicionada na própria implementação da função
