def autenticacao(usuario, senha, usuarios):
    if usuarios.get(usuario) == senha:
        print("bem vindo")
    else:
        print("invalido")    
