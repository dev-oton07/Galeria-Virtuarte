def tabelaHtml():
    from tkinter import filedialog
    import obra, webbrowser

    tiposDeArquivos = (
        ("Arquivos de texto", "*.txt"),
        ("Arquivos JSON", "*.json"),
        ("Qualquer arquivo", "*.*")
    )

    nomeDoArquivo = filedialog.askopenfilename(
        title="Selecione o arquivo",
        initialdir= r"c:\temp",
        multiple = False,
        filetypes = tiposDeArquivos
    )

    file_path = "obras.html"
    html_string = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <link rel="stylesheet" href="styleObras.css">
</head>
<body>
    <table>
        <tr id="cabeçalho" >
            <th colspan="6">
                RELATÓRIO DE OBRAS DA GALERIA VIRTUAL
            </th>
        </tr>

        <tr id="NomeColuna">

            <td>Ano/Mês</td>
            <td>Dados</td>
            <td>Estilo</td>
            <td>Autor</td>
            <td>Valor</td>
            <td>Imagem</td>
        </tr>
"""

    obra = obra.chamaobra(nomeDoArquivo, paraGravacao=False)
    valor_total_da_obra = 0.0
    total_de_anos = 0.0
    ano_atual = 0
    pri_vez = True

    for linha in obra.lercamposarquivo():


        ano = linha[0:4]
        mes = linha[4:6]
        estilo = linha[6:21]
        nome = linha[21:41]
        autor = linha[41:61]
        valor = linha[62:74]
        url = linha[75:]
     
        ano = remover0_esquerda(ano)

        if pri_vez == True:
            ano_atual = ano
            pri_vez = False
        
        if ano != ano_atual:
            html_string = html_string + f"""        <tr class="Rowtotal_de_anos">
            <td  colspan="4">Total</td>
            <td class="total_de_anos">{total_de_anos:12.2f}</td>
            <td> </td>
        </tr>

"""
            total_de_anos = 0.0
            ano_atual = ano
        html_string = html_string + f"""        <tr class="Obra">
            <td>{ano} / {mes}</td>
            <td>{nome}</td>
            <td>{estilo}</td>
            <td>{autor}</td>
            <td class="ValorObra">{valor}</td>
            <td><img class="Imagem" src="{url}" alt="{url}"></td>
        </tr>

"""
        total_de_anos += float(linha[67:79].rstrip())
        valor_total_da_obra += float(linha[67:79].rstrip())
    html_string = html_string + f"""        <tr class="Rowtotal_de_anos">
            <td colspan="4">Total</td>
            <td id="total_de_anos">{total_de_anos:12.2f}</td>
            <td> </td>
        </tr>
        <tr id="Rowvalor_total_da_obra">
            <td colspan="4">Total Geral</td>
            <td id="valor_total_da_obra">{valor_total_da_obra:12.2f}</td>
            <td> </td>
        </tr>
    </table>
</body>
</html>"""

    with open(file_path, 'w', encoding="utf-8") as html_file:
        html_file.write(html_string)
    webbrowser.open_new_tab(file_path)
    html_file.close()

def remover0_esquerda(ano):
    ano = int(ano) # tira os 0s da esquerda
    return str(ano) # volta a ser string

