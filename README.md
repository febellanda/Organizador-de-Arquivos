# Organizador de Arquivos

Script em Python, executado no terminal, que organiza os arquivos de uma pasta em subpastas separadas por extensão (`.pdf`, `.png`, `.xlsx`...). Cada operação é registrada em um arquivo de log e, ao final, o programa mostra um resumo na tela.

Projeto de estudo, feito para praticar manipulação de arquivos e pastas em Python. O enunciado do exercício está em [`documentacao.txt`](Organizador%20de%20Arquivos/documentacao.txt).

## O que o programa faz

1. Percorre todos os itens da pasta `arquivos/`.
2. Lê a extensão de cada arquivo (por exemplo, `relatorio.pdf` vira `pdf`).
3. Cria a subpasta `arquivos_organizados/<extensao>/` se ela ainda não existir.
4. **Copia** o arquivo para essa subpasta (os originais continuam em `arquivos/`).
5. Acrescenta uma linha ao `registro.log` com data, hora, nome do arquivo e destino.
6. Ao final, imprime quantos arquivos foram organizados e quais extensões foram encontradas.

## Estrutura do projeto

```
Organizador de Arquivos/
├── main.py                  # o script
├── arquivos/                # entrada: arquivos de exemplo a organizar
├── arquivos_organizados/    # saída: criada pelo script, uma subpasta por extensão
└── registro.log             # log das operações (os registros se acumulam a cada execução)
```

## Como executar

Requisitos: Python 3.6 ou superior. Só usa a biblioteca padrão (`pathlib`, `shutil`, `datetime`), então não há nada para instalar.

Os caminhos no código são relativos, então rode o script **de dentro da pasta do projeto**:

```bash
cd "Organizador de Arquivos"
python main.py
```

Saída de exemplo:

```
Arquivos organizados com sucesso!
12 arquivos organizados
Extensoes encontradas:
xlsx
docx
png
pdf
txt
jpg
```

Formato do `registro.log`:

```
02/12/2026 - 09:53 Arquivo contrato_da_empresa.pdf movido para pasta arquivos_organizados\pdf
```

## Como o código funciona

| Trecho | Papel |
| --- | --- |
| `Path("arquivos").iterdir()` | lista o conteúdo da pasta de entrada |
| `arquivo.suffix[1:]` | extensão sem o ponto, usada como nome da subpasta |
| `subpasta.mkdir(exist_ok=True, parents=True)` | cria a subpasta apenas se necessária |
| `shutil.copy(arquivo, subpasta)` | copia o arquivo para o destino |
| `open("registro.log", "a")` | abre o log em modo *append*, sem apagar o histórico |
| `extensoes_encontradas` / `contador` | alimentam o resumo final |

## O que pratiquei neste projeto

- Leitura de diretórios e manipulação de caminhos com `pathlib`
- Criação de pastas e cópia de arquivos com `shutil`
- Escrita de log com data e hora usando `datetime`
- Formatação de saída no terminal
