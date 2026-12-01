import cv2
import numpy as np

cap = cv2.VideoCapture('bouncing.mp4.mp4')
mog2 = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=25, detectShadows=True)
kernel = np.ones((5, 5), np.uint8)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 1. Obtener máscara sin fondo y limpiar sombras/ruido
    mask = mog2.apply(frame)
    _, clean_mask = cv2.threshold(mask, 250, 255, cv2.THRESH_BINARY)
    clean_mask = cv2.morphologyEx(clean_mask, cv2.MORPH_OPEN, kernel)

    # 2. Encontrar los contornos de los objetos en movimiento
    contornos, _ = cv2.findContours(clean_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 3. Dibujar los contornos sobre el video original
    for c in contornos:
        if cv2.contourArea(c) > 300:  # Filtrar ruido pequeño
            cv2.drawContours(frame, [c], -1, (0, 255, 0), 2)

    cv2.imshow('Contornos en Movimiento (Presiona Q para salir)', frame)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()