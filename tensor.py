import tensorflow as tf
from tensorflow import keras
import numpy as np


hours = np.array([1,2,3,4,5,6,7,8], dtype=float)

result = np.array([0,0,0,1,1,1,1,1], dtype=float)
model = keras.Sequential([
    
    # Hidden Layer
    keras.layers.Dense(5, activation='relu', input_shape=[1]),

    # Output Layer
    keras.layers.Dense(1, activation='sigmoid')
])


model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

model.fit(hours, result, epochs=100)

# Prediction
prediction = model.predict(np.array([9]))

print(prediction)