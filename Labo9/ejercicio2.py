import cv2
import numpy as np

cap = cv2.VideoCapture(1)
mog2 = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=25, detectShadows=True)

kernel_ruido = np.ones((5, 5), np.uint8)
kernel_relleno = np.ones((15, 15), np.uint8)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    cx, cy = w // 2, h // 2

    # learningRate bajo evita que el objeto se vuelva fondo mientras lo sostienes
    mask = mog2.apply(frame, learningRate=0.002)
    _, clean_mask = cv2.threshold(mask, 250, 255, cv2.THRESH_BINARY)

    # Quitar ruido y RELLENAR el interior del objeto
    clean_mask = cv2.morphologyEx(clean_mask, cv2.MORPH_OPEN, kernel_ruido)
    clean_mask = cv2.morphologyEx(clean_mask, cv2.MORPH_CLOSE, kernel_relleno)

    sin_fondo = cv2.bitwise_and(frame, frame, mask=clean_mask)

    contornos, _ = cv2.findContours(clean_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    objeto_en_centro = False

    for c in contornos:
        if cv2.contourArea(c) > 1000:
            x, y, cw, ch = cv2.boundingRect(c)
            cv2.rectangle(sin_fondo, (x, y), (x + cw, y + ch), (0, 255, 0), 2)

            if x < cx < x + cw and y < cy < y + ch:
                objeto_en_centro = True

    cv2.circle(sin_fondo, (cx, cy), 5, (255, 0, 0), -1)

    if objeto_en_centro:
        cv2.putText(sin_fondo, "Objeto detectado", (w - 290, h - 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow('Webcam Sin Fondo (Presiona Q para salir)', sin_fondo)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()