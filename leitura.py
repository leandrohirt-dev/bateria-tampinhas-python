import cv2
from mesa import centros

foto = cv2.imread("mesa.png")
hsv = cv2.cvtColor(
    foto, cv2.COLOR_BGR2HSV)
mascara = cv2.inRange(
    hsv, (0, 95, 70), (179, 255, 255))

def ativo(centro):
    n = cv2.countNonZero(centro)
    return int(n > centro.size / 2)

grade = [
    [ativo(c) for c in linha]
    for linha in centros(mascara)
]
print(grade)
