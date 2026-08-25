class Celular :
    def toque () :
        return print("Atende ai meu fi")
    def __init__(self,marca,cor):
        self.marca= marca 
        self.cor = cor
    def vibrar () :
        return print("*TRUM*")


zap = Celular("Iphone","vermelho")


class Celphone(Celular) : 
    def creditos (self,saldo) :
        self.saldo = saldo + saldo
        return saldo

zapzap = Celphone ("iphone","branco")

print(zapzap.creditos(10),
      zapzap.marca,
      zapzap.cor
      )
        