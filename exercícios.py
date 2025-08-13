# Crie uma lista com os números de 1 a 10 e use um loop para imprimir cada número elevado ao quadrado.
lista = [1,2,3,4,5,6,7,8,9,10]
for i in lista:
    print(f"{i}² = {i**2}")

# Dada a lista ["Python", "Java", "C++", "JavaScript"], remova o item "C++" e adicione "Ruby"
lista = ["Python", "Java", "C++", "JavaScript"]
lista.remove("C++")  # Remove o item "C++"
lista.append("Ruby")  # Adiciona "Ruby" ao final
print(lista)

# Crie um dicionário para armazenar informações de um livro, incluindo título, autor e ano de publicação. Imprima cada informação.
livro = {"Titulo" : "Qualquer",
         "Autor" : "Leandro",
          "Ano": "1989" }
print(livro)

# Escreva um programa que conta o número de ocorrências de cada caractere em uma string usando um dicionário.
def contar_caracteres(texto):
    """
    Conta o número de ocorrências de cada caractere em uma string
    """
    contador = {}

    for i in texto:
        if i in contador:
            contador[i]+=1
    else:
        contador[i]= 1
    
    return contador 

# Dada a lista ["maçã", "banana", "cereja"] e o dicionário {"maçã": 0.45, "banana": 0.30, "cereja": 0.65}, calcule o preço total da lista de compras.
lista = ["maçã", "banana", "cereja"]
dicionario = {"maçã": 0.45, "banana": 0.30, "cereja": 0.65}

total = sum(dicionario[item] for item in lista)
print(f"Total: R$ {total:.2f}")