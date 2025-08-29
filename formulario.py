nome = input("digite seu nome: ")
cidade = input("digite sua cidade: ")
idade = input("digite sua idade: ")
email = input("digite seu email:")
idade = int(idade)
print()
if idade > 18:
    print("liberado para prosseguir!")
elif idade == 18:
    print("aguarde a liberação.")
else:
    print("não liberado para prosseguir.")
print()
print("confirme suas credenciais:")
print()
print(f"seu nome: {nome}")
print(f"sua cidade: {cidade}")
print(f"sua idade: {idade}")
print(f"seu email: {email}")
print()

usuario = input("crie um nome de usuario: ")
tentativa_senha = input("crie uma senha: ")
print()
print(f"seja bem-vindo(a) {usuario}!")

tentativas = 3
while tentativas > 0:
    senha_digitada = input("para prosseguir, digite sua senha: ")
    if senha_digitada == tentativa_senha:
        print("Login realizado com sucesso!")
        break
    else:
        tentativas -= 1
        print(f"Senha incorreta. Tentativas restantes: {tentativas}")
        if tentativas == 0:
            print("Número de tentativas excedido. Acesso bloqueado.")