import time
import sys
import os

CIANO = "\033[36m"
RESET = "\033[0m"

os.system("clear")

with open("Charlie Brown Jr. - Me Encontra.lrc", "r") as arquivo:
    linhas = arquivo.readlines()

print("O vídeo começará em 3 segundos...")
time.sleep(3)
os.system("clear")

for linha in linhas:
    if "]" in linha:
        partes = linha.split("]")
        texto_letra = partes[1].strip()

        for letra in texto_letra:
            print(CIANO + letra + RESET, end="")
            sys.stdout.flush()
            time.sleep(0.08)

        print()
        time.sleep(1.5)
