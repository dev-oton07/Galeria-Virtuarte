# Galeria Virtuarte

Programa em Python, executado no terminal, para cadastrar, listar e visualizar no navegador obras de arte descritas em um arquivo de texto. Também exibe o triângulo de Pascal com o número de linhas escolhido pelo usuário.

Projeto desenvolvido na disciplina **Técnicas de Programação**.

## Autor

**Davi Oton**

## Funcionalidades

| Opção do menu | O que faz |
|---|---|
| 1 - Cadastro de obras | Acrescenta uma obra (ano, mês, estilo, nome, autor, valor e URL da imagem) ao arquivo de texto, recusando dados que não cabem no formato do arquivo. |
| 2 - Listagem de obras | Lista as obras em ordem cronológica (ano e mês) e mostra a quantidade e o valor total. |
| 3 - Relatório HTML | Gera uma tabela com as obras e suas imagens, com subtotal por ano e total geral, e abre no navegador. |
| 4 - Triângulo de Pascal | Exibe o triângulo de Pascal com o número de linhas informado. |

## Tecnologias utilizadas

- **Python**: apenas a biblioteca padrão (`tkinter`, `pathlib`, `os`, `webbrowser`). Não há dependências externas para instalar.
- **HTML**: gerado pelo programa para exibir o relatório.
- **CSS**: estilo da tabela do relatório (`cssDaObra.css`).

## Conceitos e técnicas aplicados

- Programação orientada a objetos: classe `chamaobra` (`obra.py`) e classe `Matematica` (`Mat.py`).
- Manipulação de arquivos de texto com **registros de largura fixa**, lidos por fatiamento de strings.
- Ordenação por chave numérica `(ano, mês)`.
- **Quebra de controle**: o subtotal é calculado cada vez que o ano muda.
- Geração dinâmica de HTML com f-strings.
- Validação das entradas do cadastro (ano, mês, valor e largura dos campos).
- Coeficiente binomial calculado por fatorial, usado no triângulo de Pascal.
- Caminhos de arquivo e comando de limpar a tela que não dependem do sistema operacional (`pathlib`, `os.name`).

## Organização dos arquivos

```
Galeria-Virtuarte/
├── main.py         # menu principal, cadastro, listagem e relatório HTML
├── obra.py         # classe chamaobra: leitura, ordenação, validação e gravação das obras
├── Mat.py          # classe Matematica: fatorial e triângulo de Pascal
├── cssDaObra.css   # estilo do relatório HTML
├── obra.txt        # arquivo de exemplo com obras cadastradas
└── README.md
```

O arquivo `obras.html` é criado na mesma pasta do programa quando a opção 3 é usada. Ele não é versionado (veja `.gitignore`).

## Requisitos

- **Python 3.10 ou superior**, porque o programa usa `match/case`. Recomenda-se usar a versão estável mais recente.
- **tkinter** e um **ambiente gráfico**, pois o programa abre janelas para escolher o arquivo de obras. O `tkinter` costuma vir incluído nos instaladores oficiais do Python para Windows e macOS. Em Linux baseado em Debian/Ubuntu, instale com `sudo apt install python3-tk`.
- Um navegador web, para o relatório HTML.

## Como executar

1. Baixe ou clone o repositório e entre na pasta do projeto:

   ```bash
   cd Galeria-Virtuarte
   ```

2. Execute o programa:

   ```bash
   python main.py
   ```

   Em Linux e macOS, pode ser necessário usar `python3 main.py`.

3. Escolha uma opção do menu. Nas opções 1, 2 e 3, uma janela pede o arquivo das obras: selecione `obra.txt`.

## Exemplo de utilização

Menu do programa:

```
Seja bem vindo ao nosso Programa!

================ ================

Opções:

1 - Cadastro de obras de arte
2 - Listagem de obras de arte
3 - Relatório HTML
4 - Triângulo de Pascal
0 - Terminar Programa
```

Opção 4 com 5 linhas:

```
         1          
       1   1        
     1   2   1      
   1   3   3   1    
 1   4   6   4   1  
```

Na opção 1, o programa pergunta ano, mês, estilo, nome, autor, valor e URL da imagem. Se algum dado for inválido (por exemplo, mês 13 ou nome com mais de 20 caracteres), a obra não é gravada e o motivo é informado.

## Formato do arquivo de dados

Cada linha de `obra.txt` é uma obra, com campos de largura fixa:

| Campo | Posições | Largura |
|---|---|---|
| Ano | 1 a 4 | 4 |
| Mês | 5 a 6 | 2 |
| Estilo | 7 a 21 | 15 |
| Nome | 22 a 41 | 20 |
| Autor | 42 a 61 | 20 |
| Valor (com ponto decimal) | 62 a 76 | 15 |
| URL da imagem | 77 até o fim da linha | livre |

O arquivo é lido e gravado em UTF-8. As obras de `obra.txt` são apenas exemplos; a imagem de exemplo é carregada de um site de terceiros pela URL.

## Limitações conhecidas

- O cadastro só acrescenta obras a um arquivo que já existe (a janela é de abertura de arquivo). Não há edição nem exclusão de obras pelo programa.
- Textos maiores que a largura do campo (estilo, nome e autor) são recusados.
- As imagens do relatório são carregadas pela URL: exigem internet e deixam de aparecer se o link sair do ar. Uma obra sem URL aparece sem imagem.
- No triângulo de Pascal, o alinhamento fica irregular a partir de 10 linhas, quando surgem coeficientes com 3 dígitos.
- O programa depende de janelas gráficas (`tkinter`) e não tem testes automatizados.

## Possíveis melhorias futuras

- Permitir criar um arquivo novo no cadastro.
- Permitir editar e excluir obras.
- Ajustar a largura do triângulo de Pascal ao maior coeficiente.
- Adicionar testes automatizados.
