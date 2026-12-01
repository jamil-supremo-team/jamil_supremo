import numpy as np
import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras.datasets import mnist

# Cargar nuevamente x_test y y_test 
(_, _), (x_test, y_test) = mnist.load_data()

# Cargar el modelo entrenado del Ejercicio 7
modelo_cargado = keras.models.load_model("modelo_cnn_mnist.keras")

# Índices solicitados en el Ejercicio 8:
# x_test[1] -> esperado 2
# x_test[12] -> esperado 9
# x_test[200] -> esperado 3
indices = [1, 12, 200]

fig, axes = plt.subplots(1, 3, figsize=(9, 3))

for ax, idx in zip(axes, indices):
    # Tomar muestra, normalizar entre 0 y 1, y dar forma 4D: (1, 28, 28, 1)
    muestra_norm = (x_test[idx].astype("float32") / 255.0).reshape(1, 28, 28, 1)

    # Realizar predicción
    pred_probs = modelo_cargado.predict(muestra_norm, verbose=0)
    pred_digito = int(np.argmax(pred_probs, axis=1)[0])
    confianza = float(np.max(pred_probs) * 100)

    print(f"Muestra x_test[{idx}] -> Real: {y_test[idx]} | Predicción: {pred_digito} | Confianza: {confianza:.2f}%")

    ax.imshow(x_test[idx], cmap="gray")
    ax.set_title(f"x_test[{idx}] -> Pred: {pred_digito} (Real: {y_test[idx]})")
    ax.axis("off")

plt.tight_layout()
plt.show()
