import obra as opcaodaobra
import os, tkinter as tk
from tkinter import filedialog
from Mat import Matematica
from pathlib import Path

root = tk.Tk()
root.withdraw()
root.attributes("-topmost", True)

# Pasta onde está o programa. Os arquivos que ele usa e gera (obra.txt, cssDaObra.css, obras.html)
# ficam aqui, não importa de qual pasta o programa foi executado.
PASTA_DO_PROJETO = Path(__file__).resolve().parent

def limpartela():
    os.system('cls' if os.name == 'nt' else 'clear')

def listarobras():
    gravacao = False
    tiposDeArquivos = (
        ('Arquivos de texto', '*.txt'),
        ('Arquivos JSON',     '*.json'),
        ('Qualquer arquivo',  '*.*')
    )
    print("Seja bem vindo a listagem de obras!")
    arquivo = filedialog.askopenfilename(title="Escolha o arquivo das obras",
                                            initialdir=str(PASTA_DO_PROJETO),
                                            multiple = False,
                                            filetypes=tiposDeArquivos)
    if not arquivo:
        print("Nenhum arquivo selecionado.")
        return
    obras = opcaodaobra.chamaobra(arquivo, gravacao)
    valor_total_das_obras = 0.0
    numDeObras = 0
    for dados_obra in obras.lercamposarquivo():
        print(dados_obra)
        numDeObras += 1
        valor_total_das_obras += float(dados_obra[61:76])
    print(f"O numero total de obra é: {numDeObras}\t O valor total das Obras é: {valor_total_das_obras}")
    
    input("tecle [Enter] para continuar")

    obras.fechararquivo()
    
    
def cadastrarobras():
    gravacao = True
    print("Seja bem vindo ao cadastrador de obras!")
    tiposDeArquivos = (
        ('Arquivos de texto', '*.txt'),
        ('Arquivos JSON',     '*.json'),
        ('Qualquer arquivo',  '*.*')
    )
    arquivo = filedialog.askopenfilename(title="Escolha o arquivo das obras",
                                            initialdir=str(PASTA_DO_PROJETO),
                                            multiple = False,
                                            filetypes=tiposDeArquivos)
    if not arquivo:
        print("Nenhum arquivo selecionado.")
        return
    AnoObra = input("Digite o ano que essa obra foi criada: ").strip()
    MesObra = input("Digite o mes que essa obra foi criada: ").strip()
    EstiloObra = input("Digite o Estilo da obra: ").strip()
    NomeObra = input("Digite o nome da obra: ").strip()
    AutorObra = input("DIgite o nome do autor da obra: ").strip()
    ValorObra = input("Digite o valor da obra:").strip()
    UrlObra = input("Digite o url da imagem: ").strip()
    try:
        valor_da_obra = float(ValorObra)
    except ValueError:
        print("Obra não cadastrada: o valor deve ser um número (use ponto como separador decimal).")
        return
    obras = opcaodaobra.chamaobra(arquivo, gravacao)
    try:
        obras.preenchercampos(AnoObra, MesObra, EstiloObra, NomeObra, AutorObra, valor_da_obra, UrlObra)
    except ValueError as erro:
        print(f"Obra não cadastrada: {erro}")
        return
    obras.gravarcamposarquivo()
    obras.fechararquivo()
    print("Obra cadastrada com sucesso!")

def tabelaHtml():
    from tkinter import filedialog
    import obra, webbrowser

    tiposDeArquivos = (
        ("Arquivos de texto", "*.txt"),
        ("Arquivos JSON", "*.json"),
        ("Qualquer arquivo", "*.*")
    )

    arquivo_html_da_obra = PASTA_DO_PROJETO / "obras.html"
    nomeDoArquivo = filedialog.askopenfilename(
        title="Selecione o arquivo",
        initialdir= str(PASTA_DO_PROJETO),
        multiple = False,
        filetypes = tiposDeArquivos
    )

    if not nomeDoArquivo:
        print("Nenhum arquivo selecionado.")
        return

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
        valor = itens_da_obra[61:76]
        url = itens_da_obra[76:]

        ano = remover0_esquerda(ano)

        # Obra sem URL cadastrada fica com a célula da imagem vazia, em vez de uma imagem quebrada
        if url:
            celula_imagem = f'<img class="img" src="{url}" alt="{url}">'
        else:
            celula_imagem = ""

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
                <td>{celula_imagem}</td>
        </tr>

"""
        total_de_anos += float(itens_da_obra[61:76].rstrip())
        total_de_valores += float(itens_da_obra[61:76].rstrip())
        
        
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
    webbrowser.open_new_tab(arquivo_html_da_obra.as_uri())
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
    limpartela()
    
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
    limpartela()
    tecla = input("Agradecemos por utilizar o programa!\nAperte [Enter] para encerrar o programa")
    


if __name__ == "__main__":
    principal()