# %%
arquivo = "data.csv" # Nome do arquivo

# data = open_file.read() < lê o arquivo em formato de string, tem uma maneira melhor para fazer isso
# data = open_file.readlines < Este é melhor, pois lê em uma lista com registros (cada linha em um bando de dados é um registro)
# Cada linha do arquivo virou uma posição na minha lista
# Cada linha em uma planilha é chamado de registro
# Usando redlines(), eu tenho um registro por cada elemento da minha lista
with open(arquivo) as open_file:
    lines = open_file.readlines()

for l in lines:
    print(l)

# %%

dados = dict() # Dados é um dicionário

chaves = lines[0].strip("\n").split(";") # Pegando as chaves e tirando o \n, pois ele está dentro do texto, quero tirar para fazer o dicionário
# Depois disso eu vou fatiar e tornar uma lista, a partir dos separador ";", fazendo isso ele transforma a String em uma lista
# Já que é uma lista, eu posso percorrer cada uma destas chaves
for c in chaves:
    dados[c] = [] # Colocou uma lista vazia para cada chave


# %%

for l in lines[1:]:  # Vou começar da segunda linha e indo até o final, porque a primeira são as chaves, eu quero os valores

    valores = l.strip("\n").split(";")

    for i in range(len(valores)): # Percorrendo cada linha de valores, começa a partir da posição 1 
        # Uma hora o "i" vai valer 0, depois 1  depois 2. Dentro da linha valores

        dados[chaves[i]].append(valores[i])

dados

# %%

idades = []
for i in dados["idade"]:
    idades.append(int(i))

media = sum(idades)/len(idades)
media

# %%
nome = "Henrique Risciere"
nome.split(" ")