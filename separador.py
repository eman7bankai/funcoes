def separa(palavra):
    lista = list(palavra)
    quantidade = 0
    digito = input("digite a letra ")
    for c in lista:
        if digito.lower() == c:
            quantidade += 1

    print(f"essa letra aparece {quantidade} vezes na frase")
