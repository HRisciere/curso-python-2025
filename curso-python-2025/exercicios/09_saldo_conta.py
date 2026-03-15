# %%

saldo_total = 0
flag = True
while flag:
    saldo = input("Entre com o saldo: ")
    if saldo == "":
        break  ## Sai do laço while de maneira forçada, só existe dentro de laços de repetição, ele vai sair do laço de repetição mais próximo dele

    saldo_total += float(saldo)

print("Saldo total:", saldo_total)