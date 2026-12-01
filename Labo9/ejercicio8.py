import cv2
import numpy as np

def detectar_color(h, s, v):
    if v < 50:
        return "Negro"
    if s < 40:
        return "Blanco" if v > 200 else "Gris"
    if h < 10 or h >= 170:
        return "Rojo"
    elif h < 25:
        return "Naranja"
    elif h < 35:
        return "Amarillo"
    elif h < 85:
        return "Verde"
    elif h < 130:
        return "Azul"
    elif h < 160:
        return "Morado"
    return "Rosa"

def detectar_figura(contorno):
    perimetro = cv2.arcLength(contorno, True)
    aprox = cv2.approxPolyDP(contorno, 0.03 * perimetro, True)
    vertices = len(aprox)

    if vertices == 3:
        return "Triangulo"
    elif vertices == 4:
        x, y, w, h = cv2.boundingRect(aprox)
        relacion = w / float(h)
        return "Cuadrado" if 0.90 <= relacion <= 1.10 else "Rectangulo"
    elif vertices == 5:
        return "Pentagono"
    elif vertices == 6:
        return "Hexagono"
    else:
        return "Circulo"

img = cv2.imread('figuras.png')
resultado = np.ones_like(img) * 255

gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
blur = cv2.GaussianBlur(gris, (5, 5), 0)

_, thresh = cv2.threshold(blur, 240, 255, cv2.THRESH_BINARY_INV)
if np.mean(gris) < 127:
    _, thresh = cv2.threshold(blur, 40, 255, cv2.THRESH_BINARY)

contornos, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for c in contornos:
    if cv2.contourArea(c) > 500:
        figura = detectar_figura(c)

        mascara = np.zeros(gris.shape, dtype=np.uint8)
        cv2.drawContours(mascara, [c], -1, 255, -1)
        h_mean, s_mean, v_mean, _ = cv2.mean(hsv, mask=mascara)
        color = detectar_color(h_mean, s_mean, v_mean)

        M = cv2.moments(c)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
        else:
            cx, cy = c[0][0]

        cv2.drawContours(resultado, [c], -1, (0, 255, 0), 2)
        cv2.putText(resultado, f"{figura} - {color}", (cx - 60, cy),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)

cv2.imshow('Original', img)
cv2.imshow('Figuras y Colores', resultado)
cv2.waitKey(0)
cv2.destroyAllWindows()