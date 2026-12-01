import numpy as np
from tensorflow import keras
from tensorflow.keras import layers

xs = np.array([-1,0,1,2,3 ,4], dtype = float)
ys = np.array([-1,2,5,8,11,14], dtype = float)


x_prueba = np.array([5.0, 3.3], dtype=float)
epocas = 2000


model2 = keras.Sequential()

model2.add(keras.Input(shape=(1,)))
model2.add(layers.Dense(3))
model2.add(layers.Dense(1))

model2.compile(keras.optimizers.Adam(0.02), loss="mean_squared_error")

model2.fit(xs, ys, epochs=epocas, verbose=0)
print(model2.predict(x_prueba))

model3 = keras.Sequential()

model3.add(keras.Input(shape=(1,)))
model3.add(layers.Dense(5))
model3.add(layers.Dense(1))

model3.compile(keras.optimizers.Adam(0.02), loss="mean_squared_error")

model3.fit(xs, ys, epochs=epocas, verbose=0)
print(model3.predict(x_prueba))

model4 = keras.Sequential()

model4.add(keras.Input(shape=(1,)))
model4.add(layers.Dense(5, activation="relu"))
model4.add(layers.Dense(1))

model4.compile(keras.optimizers.Adam(0.02), loss="mean_squared_error")

model4.fit(xs, ys, epochs=epocas, verbose=0)
print(model4.predict(x_prueba))
