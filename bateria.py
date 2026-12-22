from time import sleep
from leitura import grade
from mesa import sons

for coluna in zip(*grade):
    print(coluna)
    for ativo, som in zip(coluna, sons):
        if ativo:
            som.play()
    sleep(0.4)
