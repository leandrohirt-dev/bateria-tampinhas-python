# Bateria de papel com Python e OpenCV

O Python olha a imagem de uma folha com seis tampinhas, descobre onde elas estão e toca a batida. É o código do vídeo [Fiz uma bateria em Python com papel e seis tampinhas](https://youtu.be/COZQfbELu0A).

![Folha com três linhas (bumbo, caixa e chimbal), quatro colunas e seis tampinhas](mesa.png)

## Como executar

Tenha o Python instalado e [baixe o projeto em ZIP](https://github.com/leandrohirt-dev/bateria-tampinhas-python/archive/refs/heads/main.zip). Extraia os arquivos, abra o terminal dentro da pasta e execute:

```shell
python -m pip install -r requirements.txt
python bateria.py
```

No Windows, se o comando `python` não funcionar, use `py` no lugar dele.

Você vai ouvir a batida uma vez e ver isto no terminal:

```text
[[1, 0, 1, 0], [0, 1, 0, 0], [1, 1, 0, 1]]
(1, 0, 1)
(0, 1, 1)
(1, 0, 0)
(0, 0, 1)
```

## Como funciona

| Arquivo | O que faz |
| --- | --- |
| `leitura.py` | Separa as cores fortes do papel branco e marca 1 onde há tampinha e 0 onde está vazio |
| `bateria.py` | Percorre as colunas com `zip(*grade)` e toca os sons de cada uma |
| `mesa.py` | Guarda a posição dos quadradinhos na imagem e carrega os sons |

A `grade` tem uma lista por instrumento: bumbo, caixa e chimbal. O `*` entrega as três listas ao `zip`, que junta o primeiro item de cada uma, depois o segundo, e assim por diante. Cada grupo é uma coluna da folha, com os sons que tocam juntos.

## Mude a batida

1. Em `leitura.py`, troque `"mesa.png"` por `"mesa_depois.png"`. Nessa imagem, a tampinha azul saiu da segunda coluna e foi para a quarta. Antes de executar, tente prever as quatro colunas que vão aparecer.
2. Em `bateria.py`, troque `0.4` por `0.2` para tocar mais rápido.
3. Faça a batida repetir quatro vezes.

<details>
<summary>Conferir as respostas</summary>

No primeiro exercício, a caixa passa a tocar na quarta coluna, junto com o chimbal:

```text
(1, 0, 1)
(0, 0, 1)
(1, 0, 0)
(0, 1, 1)
```

No terceiro, coloque o `for` que já existe dentro de outro:

```python
for _ in range(4):
    for coluna in zip(*grade):
        print(coluna)
        for ativo, som in zip(coluna, sons):
            if ativo:
                som.play()
        sleep(0.4)
```

</details>

## Para usar a sua foto

As imagens da mesa foram criadas em 3D para o vídeo, e as posições em `mesa.py` valem para elas. Para usar uma foto sua, fotografe a folha de cima e ajuste `COLUNAS` e `LINHAS` com o centro de cada quadradinho, em pixels. Dependendo da luz e das cores das tampinhas, os limites do `cv2.inRange` em `leitura.py` também precisam mudar.

## Aprenda Python do zero

Quer aprender Python do zero? Conheça o [curso completo de Python](https://academify.com.br/#github-bateria-tampinhas).

## Licença

[MIT](LICENSE). Pode usar, modificar e compartilhar.
