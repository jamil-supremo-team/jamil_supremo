import cv2
import numpy as np

cap = cv2.VideoCapture('bouncing.mp4.mp4')

mog2 = cv2.createBackgroundSubtractorMOG2(detectShadows=True)
knn = cv2.createBackgroundSubtractorKNN(detectShadows=True)

w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)
out = cv2.VideoWriter('bouncing_sin_fondo.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    mask_mog2 = mog2.apply(frame)
    mask_knn = knn.apply(frame)

    # Limpiar sombras (grises) en MOG2 y extraer el objeto
    _, clean_mask = cv2.threshold(mask_mog2, 250, 255, cv2.THRESH_BINARY)
    resultado = cv2.bitwise_and(frame, frame, mask=clean_mask)
    out.write(resultado)

    # Mostrar comparacion lado a lado
    comparacion = np.hstack((mask_mog2, mask_knn))
    cv2.imshow('Izquierda: MOG2 | Derecha: KNN', comparacion)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()