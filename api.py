import requests

pokemon = input("Digite o nome do Pokémon: ")

url = f"https://pokeapi.co/api/v2/pokemon/{pokemon}"

resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()

    print("Nome:", dados["name"])
    print("ID:", dados["id"])
    print("Altura:", dados["height"])
    print("Peso:", dados["weight"])
else:   
    print("Pokémon não encontrado!")