import cv2
import numpy as np
import serial
import time

ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
time.sleep(2)

cap = cv2.VideoCapture(0)
mog2 = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=25, detectShadows=True)
kernel_ruido = np.ones((5, 5), np.uint8)
kernel_relleno = np.ones((15, 15), np.uint8)

MARGEN_CENTRO = 80

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    centro_pantalla = w // 2

    mask = mog2.apply(frame, learningRate=0.002)
    _, clean_mask = cv2.threshold(mask, 250, 255, cv2.THRESH_BINARY)
    clean_mask = cv2.morphologyEx(clean_mask, cv2.MORPH_OPEN, kernel_ruido)
    clean_mask = cv2.morphologyEx(clean_mask, cv2.MORPH_CLOSE, kernel_relleno)

    contornos, _ = cv2.findContours(clean_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contornos_validos = [c for c in contornos if cv2.contourArea(c) > 1500]
    num_objetos = len(contornos_validos)

    if num_objetos == 0:
        comando = 'T'
    elif num_objetos == 1:
        x, y, cw, ch = cv2.boundingRect(contornos_validos[0])
        cx = x + cw // 2
        cy = y + ch // 2
        cv2.rectangle(frame, (x, y), (x + cw, y + ch), (0, 255, 0), 2)
        cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

        if cx < centro_pantalla - MARGEN_CENTRO:
            comando = 'L'
        elif cx > centro_pantalla + MARGEN_CENTRO:
            comando = 'R'
        else:
            comando = 'F'
    else:
        comando = 'M'
        for c in contornos_validos:
            x, y, cw, ch = cv2.boundingRect(c)
            cv2.rectangle(frame, (x, y), (x + cw, y + ch), (0, 255, 255), 2)

    ser.write(comando.encode('utf-8'))

    cv2.imshow('Robot Seguidor', frame)
    if cv2.waitKey(30) & 0xFF == ord('q'):
        ser.write(b'S')
        break

cap.release()
ser.close()
cv2.destroyAllWindows()