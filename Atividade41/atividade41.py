# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234"). Mostre uma mensagem de erro a cada tentativa incorreta.
senha_correta = 1234
senha_digitada = "" 
while senha_digitada != senha_correta:
    senha_digitada = input("Digite sua senha: ")
    if senha_digitada != senha_correta:
        print("senha_incorreta!= Tente Novamente")
print("Login realizado com sucesso!")


    