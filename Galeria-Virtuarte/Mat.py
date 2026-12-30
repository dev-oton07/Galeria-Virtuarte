class Matematica:
    def __init__(self, inteiro ):
        self._numeroBase = inteiro

    def fatorial (self, x):
        total = 1
        for contador in range (1, x+1,1):
            total *= contador

        return total

    def triangulo_de_Pascal(self):
        numero_de_linhas = self._numeroBase
        for n in range(numero_de_linhas):
            linha = ''
            for k in range(n + 1): #n + 1 é feito por causa, porque no inicio da contagem começa em 0
                coeficiente = self.fatorial(n) // (self.fatorial(k) * self.fatorial(n - k))
                linha += str(coeficiente).rjust(2) + ' ' * 2  # Adiciona o coeficiente e espaços em branco
            
            print(linha.center(numero_de_linhas * 4))