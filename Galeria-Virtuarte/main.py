import obra as opcaodaobra
import os, tkinter as tk
from tkinter import filedialog
from Mat import Matematica

root = tk.Tk()
root.withdraw()
root.attributes("-topmost", True)

def listarobras():
    gravacao = False
    tiposDeArquivos = (
        ('Arquivos de texto', '*.TXT'),
        ('Arquivos JSON',     '*.json'),
        ('Qualquer arquivo',  '*.*')
    )
    print("Seja bem vindo a listagem de obras!")
    arquivo = filedialog.askopenfilename(title="Escolha o arquivo das obras",
                                            initialdir='C:',
                                            multiple = False,
                                            filetypes=tiposDeArquivos)
    obras = opcaodaobra.chamaobra(arquivo, gravacao)
    valor_total_das_obras = 0.0
    numDeObras = 0
    for dados_obra in obras.lercamposarquivo():
        print(dados_obra)
        numDeObras += 1
        valor_total_das_obras += float(dados_obra[61:73])
    print(f"O numero total de obra é: {numDeObras}\t O valor total das Obras é: {valor_total_das_obras}")
    
    input("tecle [Enter] para continuar")

    obras.fechararquivo()
    
    
def cadastrarobras():
    gravacao = True
    print("Seja bem vindo ao cadastrador de obras!")
    tiposDeArquivos = (
        ('Arquivos de texto', '*.TXT'),
        ('Arquivos JSON',     '*.json'),
        ('Qualquer arquivo',  '*.*')
    )
    arquivo = filedialog.askopenfilename(title="Escolha o arquivo das obras",
                                            initialdir='C:',
                                            multiple = False,
                                            filetypes=tiposDeArquivos)
    AnoObra = input("Digite o ano que essa obra foi criada: ")
    MesObra = input("Digite o mes que essa obra foi criada: ")
    EstiloObra = input("Digite o Estilo da obra: ")
    NomeObra = input("Digite o nome da obra: ")
    AutorObra = input("DIgite o nome do autor da obra: ")
    ValorObra = float(input("Digite o valor da obra:"))
    UrlObra = input("Digite o url da imagem: ")
    obras = opcaodaobra.chamaobra(arquivo, gravacao)
    obras.preenchercampos(AnoObra, MesObra, EstiloObra, NomeObra, AutorObra, ValorObra, UrlObra)
    obras.gravarcamposarquivo()
    obras.fechararquivo()

def tabelaHtml():
    from tkinter import filedialog
    import obra, webbrowser

    tiposDeArquivos = (
        ("Arquivos de texto", "*.txt"),
        ("Arquivos JSON", "*.json"),
        ("Qualquer arquivo", "*.*")
    )

    arquivo_html_da_obra = "obras.html"
    nomeDoArquivo = filedialog.askopenfilename(
        title="Selecione o arquivo",
        initialdir= r"c:\temp",
        multiple = False,
        filetypes = tiposDeArquivos
    )

    codigo_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Obras no html</title>
    <link    href="cssDaObra.css" rel="stylesheet">
</head>
<body>
    <table>
        <tr id="cabecalho" >
            <th colspan="6">RELATÓRIO DE OBRAS DA GALERIA VIRTUAL</th>
        </tr>
        <tr id="coluna">
            <td>Ano/Mes</td>
            <td>Dados</td>
            <td>Estilo</td>
            <td>Autor</td>
            <td>Valor</td>
            <td>Imagem</td>
        </tr>

"""
    Aobra = obra.chamaobra(nomeDoArquivo, abertogravacao = False)
    ano_atual = 0
    total_de_anos = 0.0
    total_de_valores = 0.0
    ano_atual = 0
    primeira_vez = True
    for itens_da_obra in Aobra.lercamposarquivo():
        ano = itens_da_obra[0:4]
        mes = itens_da_obra[4:6]
        estilo = itens_da_obra[6:21]
        nome = itens_da_obra[21:41]
        autor = itens_da_obra[41:61]
        valor = itens_da_obra[61:73]
        url = itens_da_obra[73:]

        ano = remover0_esquerda(ano)

        if primeira_vez == True:
            ano_atual = ano
            primeira_vez = False

        if ano != ano_atual:
            codigo_html = codigo_html  + f"""        
            <tr class="alinhamentoCentralizacaoDoAno">
            <td  colspan="4">Total</td>
            <td class="centralizaçaoDoAno">{total_de_anos:12.2f}</td>
        </tr>
    """
            total_de_anos = 0.0
            ano_atual = ano
        
        codigo_html = codigo_html + f"""
            <tr class="fundoDaObra">
                <td>{ano} / {mes}</td>
                <td>{nome}</td>
                <td>{estilo}</td>
                <td>{autor}</td>
                <td class="alinhaObra">{valor}</td>
                <td><img class="img" src="{url}" alt="{url}"></td>
        </tr>

"""
        total_de_anos += float(itens_da_obra[61:73].rstrip())
        total_de_valores += float(itens_da_obra[61:73].rstrip())
        
        
    codigo_html = codigo_html + f"""        
        <tr class="alinhamentoCentralizacaoDoAno">
                <td colspan="4">Total</td>
                <td id="alinhamentoDoAno">{total_de_anos:12.2f}</td>
                <td> </td>
        </tr>
        <tr id="alinhamentoCorDoValor">
            <td colspan="4">Valor Total da Obra</td>
            <td id="alinhamentoDoValor">{total_de_valores:12.2f}</td>
            <td> </td>
        </tr>
    </table>
</body>
</html>
"""


    with open(arquivo_html_da_obra, 'w', encoding="utf-8") as arquivo:
        arquivo.write(codigo_html)
    webbrowser.open_new_tab(arquivo_html_da_obra)
    arquivo.close()


def remover0_esquerda(ano):
    ano = int(ano)
    return str(ano)


def tripascal():
    print("Seja bem vindo ao triangulo de Pascal")
    linhas = int(input("Digite o número de linhas que você quer ver: "))
    pascal = Matematica(linhas)
    pascal.triangulo_de_Pascal()

def principal():
    os.system('cls') or None
    
    opcao = "-"
    while opcao != "0":
        print("Seja bem vindo ao nosso Programa!\n")
        print("================ ================\n")
        print("Opções:\n")
        print("1 - Cadastro de obras de arte")
        print("2 - Listagem de obras de arte")
        print("3 - Relatório HTML")
        print("4 - Triângulo de Pascal")
        print("0 - Terminar Programa")
        opcao = input("Digite a opçõo desejada: ")
        match opcao:
            case "1": cadastrarobras()
            case "2": listarobras()
            case "3": tabelaHtml()
            case "4": tripascal()
    os.system('cls') or None
    tecla = input("Agradecemos por utilizar o programa!\nAperte [Enter] para encerrar o programa")
    


if __name__ == "__main__":
    principal()