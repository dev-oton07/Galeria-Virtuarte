class chamaobra: 

    def __init__(self, nomeArq : str, abertogravacao : bool):
        self._arquivo = nomeArq
        self._abertopgravacao = abertogravacao
        self.arquivo = ""
        self.ano = ""
        self.mes = ""
        self.estilo = ""
        self.nome = ""
        self.autor = ""
        self.valor = 0.0
        self.url = ""
        self.lista = ""

    def lercamposarquivo(self):
        if self._abertopgravacao == False:
            import os
            comando = f'sort {self._arquivo} /o ordenar.txt /+1'
            os.system(comando) or None
            self.arquivo = open("ordenar.txt", "r")
            linha = "-"
            lista_obras = []
            while linha != "":
                linha = self.arquivo.readline()
                if linha != "":
                    self.ano = linha[0:4]
                    self.mes = linha[4:6]
                    self.estilo = linha[6:21]
                    self.nome = linha[21:41]
                    self.autor = linha[41:61]
                    self.valor = linha[61:73]
                    self.url = linha[73:]
                    linha_da_obra = f"{self.ano}{self.mes}{self.estilo}{self.nome}{self.autor}{self.valor}{self.url}"
                    lista_obras.append(linha_da_obra)
            
            return lista_obras

    def preenchercampos(self, ano, mes, estilo, nome, autor, valor : float, url):
        self.ano = ano.ljust(4)
        self.mes = mes.ljust(2)
        self.estilo = estilo.ljust(15)
        self.nome = nome.ljust(20)
        self.autor = autor.ljust(20)
        self.valor = str(valor).ljust(15)
        self.url = url.ljust(100)

    def gravarcamposarquivo(self):
        if self._abertopgravacao == True:
            self.arquivo = open(f"{self._arquivo}", "a")
            lista = f"{self.ano}{self.mes}{self.estilo}{self.nome}{self.autor}{self.valor}{self.url}\n"
            texto = self.arquivo.write(lista)

    def fechararquivo(self):
        if self._abertopgravacao == True:
            self.arquivo.close()
            

    def __str__(self):
        return f"{self.ano} {self.mes} {self.estilo} {self.nome} {self.autor} {self.valor} {self.url}"
    
    def compararCom(self, outraObra : str) -> int:
        tamObra1 = len(self.ano + self.mes + self.autor + self.nome)
        tamObra2 = outraObra
        if tamObra1 < tamObra2:
            return -1
        elif tamObra1 == tamObra2:
            return 0
        else:
            return 1
    
