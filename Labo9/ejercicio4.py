import cv2
import numpy as np

# 1. Cargar la imagen
img = cv2.imread('monedas.jpg')

# 2. Convertir a escala de grises y aplicar desenfoque para suavizar texturas internas
gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gris_blur = cv2.GaussianBlur(gris, (15, 15), 0)

# 3. Detectar los círculos (monedas) mediante Transformada de Hough
circulos = cv2.HoughCircles(
    gris_blur,
    cv2.HOUGH_GRADIENT,
    dp=1.2,
    minDist=210,
    param1=80,
    param2=38,
    minRadius=115,
    maxRadius=155
)

# 4. Contar y dibujar las monedas detectadas
total_monedas = 0
if circulos is not None:
    circulos = np.uint16(np.around(circulos))
    total_monedas = len(circulos[0])

    for i, (x, y, r) in enumerate(circulos[0, :], start=1):
        cv2.circle(img, (x, y), r, (0, 255, 0), 3)
        cv2.circle(img, (x, y), 4, (0, 0, 255), -1)
        cv2.putText(img, str(i), (x - 10, y + 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 3)

# 5. Mostrar resultado en consola y en la imagen
print(f"Número de monedas detectadas: {total_monedas}")
cv2.putText(img, f"Monedas: {total_monedas}", (20, 45),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

cv2.imshow('Deteccion de Monedas', img)
cv2.waitKey(0)
cv2.destroyAllWindows()