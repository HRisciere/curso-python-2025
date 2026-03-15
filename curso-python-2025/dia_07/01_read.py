# %%
nome_arquivo = "historia.txt"  # < Primeira coisa, definir o nome do arquivo

open_file = open(nome_arquivo) # < Abrir o arquivo

# %%
conteudo = open_file.read() # < Ler o arquivo

print(conteudo)

# %%

open_file.close()  # Uma vez que abriu o arquivo, é sempre importante fechar ele. 
#Para garantir que depois pode modificar o arquivo com outro software, ou abrir pelo vscode e alterar, isso não vai corromper o arquivo

# %%
nome_arquivo = "historia.txt"

# Melhor maneira de abrir e fechar o arquivo, FAZER SEMPRE ASSIM !!

# A linha abaixo significa "Enquanto este arquivo estiver aberto, você está atribuindo a leitura do arquivo á variável "open_file".
# Em baixo eu irei processar o dado.
# O comando abaixo irá, abrir o arquivo, processar o dado e fechar, ele irá fazer sozinho.
# Ele irá abrir o arquivo com o "with", atribuir o arquivo ao "open_file", ler o conteúdo dele e depois de sair do bloco de código do with, ele já vai fechar o arquivo de forma automática.
with open(nome_arquivo) as open_file: # É como se fosse esta linha "open_file = open(nome_arquivo)"
    conteudo = open_file.read()

print(conteudo)