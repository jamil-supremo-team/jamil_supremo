import numpy as np
import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.datasets import mnist
from tensorflow.keras.utils import to_categorical

# 1. Cargar el dataset MNIST (60,000 train / 10,000 test)
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# 2. Redimensionar a 4 dimensiones: (muestras, 28, 28, 1)
x_train_4d = x_train.reshape(-1, 28, 28, 1)
x_test_4d = x_test.reshape(-1, 28, 28, 1)

# 3. Normalizar píxeles dividiendo entre 255.0
x_train_norm = x_train_4d.astype("float32") / 255.0
x_test_norm = x_test_4d.astype("float32") / 255.0

# 4. Codificación one-hot a las etiquetas (dígitos del 0 al 9)
y_train_cat = to_categorical(y_train, num_classes=10)
y_test_cat = to_categorical(y_test, num_classes=10)

print("x_train_norm shape:", x_train_norm.shape)
print("x_test_norm shape:", x_test_norm.shape)
print("y_train_cat shape:", y_train_cat.shape)

# Construir la red neuronal convolucional (CNN)
model = keras.Sequential([
    layers.Input(shape=(28, 28, 1)),
    layers.Conv2D(32, kernel_size=(3, 3), activation="relu"),
    layers.MaxPooling2D(pool_size=(2, 2)),
    layers.Conv2D(64, kernel_size=(3, 3), activation="relu"),
    layers.MaxPooling2D(pool_size=(2, 2)),
    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dense(10, activation="softmax")
])

# Compilar el modelo
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# Entrenar el modelo
history = model.fit(
    x_train_norm,
    y_train_cat,
    epochs=5,
    batch_size=128,
    validation_split=0.1
)

# Evaluar en el conjunto de prueba
test_loss, test_acc = model.evaluate(x_test_norm, y_test_cat, verbose=0)
print(f"Precisión en test: {test_acc * 100:.2f}%")

# Guardar el modelo entrenado para usarlo en el Ejercicio 8
model.save("modelo_cnn_mnist.keras")
print("Modelo guardado en 'modelo_cnn_mnist.keras'")
