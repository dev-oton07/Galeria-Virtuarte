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
            with open(self._arquivo, "r", encoding="utf-8") as arquivo_das_obras:
                linhas = [linha for linha in arquivo_das_obras if linha.strip() != ""]

            # Ordena por ano e mês comparando NÚMEROS. Comparar como texto colocaria "10" antes
            # de "8 ". A própria linha entra como critério de desempate.
            linhas.sort(key=lambda linha: (int(linha[0:4]), int(linha[4:6]), linha))

            lista_obras = []
            for linha in linhas:
                self.ano = linha[0:4]
                self.mes = linha[4:6]
                self.estilo = linha[6:21]
                self.nome = linha[21:41]
                self.autor = linha[41:61]
                self.valor = linha[61:76]
                self.url = linha[76:].strip()
                linha_da_obra = f"{self.ano}{self.mes}{self.estilo}{self.nome}{self.autor}{self.valor}{self.url}"
                lista_obras.append(linha_da_obra)

            return lista_obras

    def preenchercampos(self, ano, mes, estilo, nome, autor, valor : float, url):
        self._validarcampos(ano, mes, estilo, nome, autor, valor)
        self.ano = ano.ljust(4)
        self.mes = mes.ljust(2)
        self.estilo = estilo.ljust(15)
        self.nome = nome.ljust(20)
        self.autor = autor.ljust(20)
        self.valor = str(valor).ljust(15)
        self.url = url.ljust(100)

    def _validarcampos(self, ano, mes, estilo, nome, autor, valor):
        # Cada campo ocupa uma largura fixa no arquivo. Se um texto passar da largura, os campos
        # seguintes ficam deslocados e o registro é lido errado depois. A URL é o último campo
        # e vai até o fim da linha, por isso não tem limite.
        if not (ano.isdecimal() and len(ano) <= 4):
            raise ValueError("o ano deve ter até 4 dígitos numéricos.")
        if not (mes.isdecimal() and len(mes) <= 2 and 1 <= int(mes) <= 12):
            raise ValueError("o mês deve ser um número de 1 a 12.")
        limites = (("estilo", estilo, 15), ("nome", nome, 20), ("autor", autor, 20), ("valor", str(valor), 15))
        for campo, texto, largura in limites:
            if len(texto) > largura:
                raise ValueError(f"o campo {campo} aceita no máximo {largura} caracteres.")

    def gravarcamposarquivo(self):
        if self._abertopgravacao == True:
            self.arquivo = open(f"{self._arquivo}", "a", encoding="utf-8")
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
    
