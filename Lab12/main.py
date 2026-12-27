
# LAB 12
# Neural Networks for Handwritten Digit Recognition

# 1. Import Libraries

import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
import matplotlib.pyplot as plt
from autils import *
from public_tests import *
import warnings
import logging



logging.getLogger("tensorflow").setLevel(logging.ERROR)
tf.autograph.set_verbosity(0)
warnings.simplefilter(action='ignore', category=FutureWarning)


# 2. Load Dataset

X, y = load_data()


# 3. View Dataset Variables

print('The first element of X is: ', X[0])

print('The first element of y is: ', y[0,0])
print('The last element of y is: ', y[-1,0])


# 4. Check Dimensions

print('The shape of X is: ' + str(X.shape))
print('The shape of y is: ' + str(y.shape))


# 5. Visualize Dataset

m, n = X.shape

fig, axes = plt.subplots(8,8, figsize=(8,8))
fig.tight_layout(pad=0.1)

for i,ax in enumerate(axes.flat):

    random_index = np.random.randint(m)

    X_random_reshaped = X[random_index].reshape((20,20)).T

    ax.imshow(X_random_reshaped, cmap='gray')

    ax.set_title(y[random_index,0])
    ax.set_axis_off()

plt.show()


# 6. EXERCISE 1 - TensorFlow Model

# UNQ_C1


model = Sequential([
    tf.keras.Input(shape=(400,)),
    Dense(25, activation='sigmoid', name='layer1'),
    Dense(15, activation='sigmoid', name='layer2'),
    Dense(1, activation='sigmoid', name='layer3')
], name="my_model")

# Compile Model
model.compile(
    loss=tf.keras.losses.BinaryCrossentropy(),
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001)
)



# 7. Display Model Summary

model.summary()

# 8. Test Exercise 1

test_c1(model)


# 9. Calculate Number of Parameters

L1_num_params = 400 * 25 + 25

L2_num_params = 25 * 15 + 15

L3_num_params = 15 * 1 + 1

print("L1 params = ", L1_num_params,
      ", L2 params = ", L2_num_params,
      ", L3 params = ", L3_num_params)


# 10. Extract Layers

[layer1, layer2, layer3] = model.layers


# 11. Examine Weight Shapes

W1,b1 = layer1.get_weights()

W2,b2 = layer2.get_weights()

W3,b3 = layer3.get_weights()

print(f"W1 shape = {W1.shape}, b1 shape = {b1.shape}")

print(f"W2 shape = {W2.shape}, b2 shape = {b2.shape}")

print(f"W3 shape = {W3.shape}, b3 shape = {b3.shape}")


# 12. Display Final Layer Weights

print(model.layers[2].weights)



# 14. Train Model

model.fit(
    X,y,
    epochs=20
)


# 15. Make Predictions Using TensorFlow

prediction = model.predict(X[0].reshape(1,400), verbose=0)

print("Predicting a zero:", prediction)

prediction = model.predict(X[500].reshape(1,400), verbose=0)

print("Predicting a one:", prediction)


# 16. Apply Threshold

if prediction >= 0.5:
    yhat = 1
else:
    yhat = 0

print("Prediction after threshold:", yhat)


# 17. Visualize TensorFlow Predictions

m, n = X.shape

fig, axes = plt.subplots(8,8, figsize=(8,8))

fig.tight_layout(pad=0.1, rect=[0, 0.03, 1, 0.92])

for i,ax in enumerate(axes.flat):

    random_index = np.random.randint(m)

    X_random_reshaped = X[random_index].reshape((20,20)).T

    ax.imshow(X_random_reshaped, cmap='gray')

    prediction = model.predict(
        X[random_index].reshape(1,400),
        verbose=0
    )

    if prediction >= 0.5:
        yhat = 1
    else:
        yhat = 0

    ax.set_title(f"{y[random_index,0]},{yhat}")

    ax.set_axis_off()

fig.suptitle("Label, yhat", fontsize=16)

plt.show()


# 18. EXERCISE 2 - NumPy Model Implementation

# UNQ_C2

def my_dense(a_in, W, b, g):

    units = W.shape[1]

    a_out = np.zeros(units)

    for j in range(units):

        z = np.dot(W[:,j], a_in) + b[j]

        a_out[j] = g(z)

    return a_out


# 19. Quick Check

x_tst = 0.1*np.arange(1,3,1).reshape(2,)

W_tst = 0.1*np.arange(1,7,1).reshape(2,3)

b_tst = 0.1*np.arange(1,4,1).reshape(3,)

A_tst = my_dense(x_tst, W_tst, b_tst, sigmoid)

print(A_tst)


# 20. Test Exercise 2

test_c2(my_dense)


# 21. Create Three-Layer NumPy Network

def my_sequential(x, W1, b1, W2, b2, W3, b3):

    a1 = my_dense(x, W1, b1, sigmoid)

    a2 = my_dense(a1, W2, b2, sigmoid)

    a3 = my_dense(a2, W3, b3, sigmoid)

    return a3


# 22. Copy Trained Weights From TensorFlow

W1_tmp,b1_tmp = layer1.get_weights()

W2_tmp,b2_tmp = layer2.get_weights()

W3_tmp,b3_tmp = layer3.get_weights()


# 23. Make Predictions Using NumPy

prediction = my_sequential(
    X[0], W1_tmp, b1_tmp,
    W2_tmp, b2_tmp,
    W3_tmp, b3_tmp
)

if prediction >= 0.5:
    yhat = 1
else:
    yhat = 0

print("yhat = ", yhat, " label= ", y[0,0])


prediction = my_sequential(
    X[500], W1_tmp, b1_tmp,
    W2_tmp, b2_tmp,
    W3_tmp, b3_tmp
)

if prediction >= 0.5:
    yhat = 1
else:
    yhat = 0

print("yhat = ", yhat, " label= ", y[500,0])


# 24. Compare TensorFlow and NumPy Predictions

m, n = X.shape

fig, axes = plt.subplots(8,8, figsize=(8,8))

fig.tight_layout(pad=0.1, rect=[0, 0.03, 1, 0.92])

for i,ax in enumerate(axes.flat):

    random_index = np.random.randint(m)

    X_random_reshaped = X[random_index].reshape((20,20)).T

    ax.imshow(X_random_reshaped, cmap='gray')

    my_prediction = my_sequential(
        X[random_index],
        W1_tmp, b1_tmp,
        W2_tmp, b2_tmp,
        W3_tmp, b3_tmp
    )

    my_yhat = int(my_prediction >= 0.5)

    tf_prediction = model.predict(
        X[random_index].reshape(1,400),
        verbose=0
    )

    tf_yhat = int(tf_prediction >= 0.5)

    ax.set_title(
        f"{y[random_index,0]},{tf_yhat},{my_yhat}"
    )

    ax.set_axis_off()

fig.suptitle(
    "Label, yhat Tensorflow, yhat Numpy",
    fontsize=16
)

plt.show()


# 25. EXERCISE 3 - Vectorized NumPy Model
# Optional Exercise

# UNQ_C3

def my_dense_v(A_in, W, b, g):

    Z = np.matmul(A_in, W) + b

    A_out = g(Z)

    return A_out


# 26. Quick Check for Vectorized Function

X_tst = 0.1*np.arange(1,9,1).reshape(4,2)

W_tst = 0.1*np.arange(1,7,1).reshape(2,3)

b_tst = 0.1*np.arange(1,4,1).reshape(1,3)

A_tst = my_dense_v(X_tst, W_tst, b_tst, sigmoid)

print(A_tst)


# 27. Test Exercise 3

test_c3(my_dense_v)


# 28. Create Vectorized Three-Layer Network

def my_sequential_v(X, W1, b1, W2, b2, W3, b3):

    A1 = my_dense_v(X, W1, b1, sigmoid)

    A2 = my_dense_v(A1, W2, b2, sigmoid)

    A3 = my_dense_v(A2, W3, b3, sigmoid)

    return A3


# 29. Copy Trained Weights

W1_tmp,b1_tmp = layer1.get_weights()

W2_tmp,b2_tmp = layer2.get_weights()

W3_tmp,b3_tmp = layer3.get_weights()


# 30. Make Predictions for All Examples

Prediction = my_sequential_v(
    X, W1_tmp, b1_tmp,
    W2_tmp, b2_tmp,
    W3_tmp, b3_tmp
)

print("Prediction shape:", Prediction.shape)


# 31. Apply Threshold to All Predictions

Yhat = (Prediction >= 0.5).astype(int)

print(
    "predict a zero: ", Yhat[0],
    "predict a one: ", Yhat[500]
)


# 32. Visualize Final Predictions

m, n = X.shape

fig, axes = plt.subplots(8,8, figsize=(8,8))

fig.tight_layout(pad=0.1, rect=[0, 0.03, 1, 0.92])

for i,ax in enumerate(axes.flat):

    random_index = np.random.randint(m)

    X_random_reshaped = X[random_index].reshape((20,20)).T

    ax.imshow(X_random_reshaped, cmap='gray')

    ax.set_title(
        f"{y[random_index,0]}, {Yhat[random_index,0]}"
    )

    ax.set_axis_off()

fig.suptitle("Label, Yhat", fontsize=16)

plt.show()


# 33. Display a Misclassified Image

fig = plt.figure(figsize=(1,1))

errors = np.where(y != Yhat)

random_index = errors[0][0]

X_random_reshaped = X[random_index].reshape((20,20)).T

plt.imshow(X_random_reshaped, cmap='gray')

plt.title(f"{y[random_index,0]}, {Yhat[random_index,0]}")

plt.axis('off')

plt.show()

