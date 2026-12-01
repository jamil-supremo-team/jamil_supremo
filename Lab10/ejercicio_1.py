import numpy as np
from tensorflow import keras
from tensorflow.keras import layers
import pandas as pd





xs = np.array([-1,0,1,2,3 ,4], dtype = float)
ys = np.array([-1,2,5,8,11,14], dtype = float)


model = keras.Sequential()


model.add(keras.Input(shape=(1,)))
model.add(layers.Dense(1))


model.compile(keras.optimizers.Adam(0.02), loss='mean_squared_error')


model.fit(xs,ys,epochs=500)

predictions = model.predict(xs)
print(predictions)

loss = model.evaluate(xs, ys)
print("The loss is {}".format(loss))

print(model.predict(np.array([5.0], dtype=float)))
print(model.predict(np.array([3.3], dtype=float)))
