

import numpy as np

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
# ==============================
# Load the Iris Dataset
# ==============================

iris = load_iris()

X = iris.data
y = iris.target

print("Dataset Shape :", X.shape)
print("Labels Shape  :", y.shape)

print("\nFirst Input Sample:")
print(X[0])

print("\nFirst Label:")
print(y[0])

print("\nClass Names:")
print(iris.target_names)
# ==============================
# Split Dataset into Training and Testing
# ==============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape :", X_train.shape)
print("Testing Data Shape  :", X_test.shape)

# ==============================
# Build the Neural Network
# ==============================

model = Sequential([
    Dense(8, activation='relu', input_shape=(4,)),
    Dense(3, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

print("\nNeural Network Created Successfully!")
model.summary()

# ==============================
# Train the Neural Network
# ==============================

history = model.fit(
    X_train,
    y_train,
    epochs=100,
    batch_size=8,
    verbose=1
)

# ==============================
# Evaluate the Model
# ==============================

test_loss, test_accuracy = model.evaluate(X_test, y_test, verbose=0)

print("\nTest Accuracy : {:.2f}%".format(test_accuracy * 100))
print("Test Loss     :", test_loss)

# ==============================
# Extract Trained Weights
# ==============================

weights = model.get_weights()

print("\nNumber of Arrays :", len(weights))

print("\nInput -> Hidden Weights Shape :", weights[0].shape)
print("Hidden Bias Shape            :", weights[1].shape)

print("Hidden -> Output Weights Shape :", weights[2].shape)
print("Output Bias Shape              :", weights[3].shape)

# ==============================
# Convert Float to Fixed Point
# ==============================

SCALE = 256

fixed_weights = []

for array in weights:
    fixed_array = np.round(array * SCALE).astype(np.int16)
    fixed_weights.append(fixed_array)

print("\nConversion to Fixed Point Completed!")

print("\nExample Floating Weight:")
print(weights[0][0][0])

print("\nConverted Fixed Weight:")
print(fixed_weights[0][0][0])

# ==============================
# Save Weights and Biases
# ==============================

import os

os.makedirs("../weights", exist_ok=True)

# Save Input -> Hidden Weights
np.savetxt(
    "../weights/input_hidden_weights.mem",
    fixed_weights[0].flatten(),
    fmt="%d"
)

# Save Hidden Biases
np.savetxt(
    "../weights/hidden_bias.mem",
    fixed_weights[1],
    fmt="%d"
)

# Save Hidden -> Output Weights
np.savetxt(
    "../weights/hidden_output_weights.mem",
    fixed_weights[2].flatten(),
    fmt="%d"
)

# Save Output Biases
np.savetxt(
    "../weights/output_bias.mem",
    fixed_weights[3],
    fmt="%d"
)

print("\nWeight files generated successfully!")

# ==============================
# Save Test Inputs
# ==============================

fixed_test = np.round(X_test * SCALE).astype(np.int16)

np.savetxt(
    "../weights/test_data.mem",
    fixed_test,
    fmt="%d"
)

np.savetxt(
    "../weights/test_labels.mem",
    y_test,
    fmt="%d"
)

print("Test data generated successfully!")