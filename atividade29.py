# Simule um sistema que solicita uma senha e, em seguida, um código de verificação. 
# O login só deve ser autorizado se ambos estiverem corretos.
# Caso contrário, exiba uma mensagem de erro.

import os

senhacorreta = "Senha123"
codigo = 12345


senha = input("Digite sua senha: ")

if senha == senhacorreta:
    print("Senha correta")

else:
    print("Senha incorreta")
    os._exit(0)

codigoverificar = int(input("Digite o código de verificação: "))

if codigoverificar == codigo:
    print("Login realizado com sucesso!")

else:
    print("Código incorreto")
    

