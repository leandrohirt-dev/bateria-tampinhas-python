"""Posições dos quadradinhos na imagem e sons da bateria."""
import os
from pathlib import Path

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame

# Centro de cada quadradinho, em pixels, numa imagem de 1080 x 1080.
COLUNAS = (345, 525, 706, 886)
LINHAS = (444, 592, 740)
METADE = 39  # cada recorte tem 78 x 78 pixels


def centros(mascara):
    """Devolve o centro de cada quadradinho, linha por linha."""
    return [
        [mascara[y - METADE:y + METADE, x - METADE:x + METADE] for x in COLUNAS]
        for y in LINHAS
    ]


def carregar(nome, volume):
    som = pygame.mixer.Sound(Path(__file__).parent / "sons" / f"{nome}.wav")
    som.set_volume(volume)
    return som


pygame.mixer.init()

# A mesma ordem das linhas da folha.
sons = [
    carregar("bumbo", 0.6),
    carregar("caixa", 0.7),
    carregar("chimbal", 0.3),
]
