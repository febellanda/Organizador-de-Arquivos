from datetime import datetime
from pathlib import Path
import shutil

pasta_organizada = Path("arquivos_organizados")
arquivo_log = Path("registro.log")

contador = 0
extensoes_encontradas = []

for arquivo in Path("arquivos").iterdir():
    extensao = arquivo.suffix[1:]
    subpasta = pasta_organizada/extensao
    if not subpasta.exists():
        subpasta.mkdir(exist_ok=True, parents=True)

    if extensao not in extensoes_encontradas:
        extensoes_encontradas.append(extensao)
    shutil.copy(arquivo, subpasta)
    with open("registro.log", "a", encoding="utf-8") as log:
        agora = datetime.now()
        log.write(agora.strftime(f"%d/%m/%Y - %H:%M Arquivo {arquivo.name} movido para pasta {subpasta}\n"))

    contador += 1

print(f"Arquivos organizados com sucesso!\n{contador} arquivos organizados")
print("Extensoes encontradas: ")
for extensao in extensoes_encontradas:
    print(extensao)