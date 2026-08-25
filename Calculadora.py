def somar (a,b) :
    return a +b 

def subtrarir(a,b) :
    return a - b

def multi(a,b) : 
    return a*b 

def dividir (a,b) :
    return a/b



while True : 
    print("\n ===CALCULADORA====")
    print("1-somar")
    print("2-subtrair")
    print("3-mutiplicar")
    print("4-dividir")
    print("5-Sair")

    opccao = input ("Digite uma opção")

    valor1 = float(input("Digite o 1º valor"))
    valor2 = float(input("Digite o 2º valor"))

    if opccao == "5" :
        break

    if opccao == "1":
        print(f"Resultado:{somar(valor1,valor2)}")
        break


