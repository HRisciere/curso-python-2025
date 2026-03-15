# %%

# txt = "Meu novo arquivo!"
txt = "Meu novo arquivo de texto!"

nome_arquivo = "historia_02.txt" # < Nome do arquivo que queremos escrever

with open(nome_arquivo, mode="a") as open_file: # < Primeira coisa, abrir o arquivo, para escrever.
    open_file.write(txt) 

# mode é se a gente que ser em formato de leitura ou escrita, o padrão dele é "r" de read, eu não quero fazer leitura
# quero fazer escrita, então coloca "w", de write, mode de escrita.
# Se eu apenas trocar o que está escrito em "txt", ele vai sobrescrever o que estava anteriormente
# Colocando "a" no lugar de "w", ele escreve o texto no final, sem sobrescrever o texto que já estava lá
