import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------
# 1. CREATE OUR OWN DATASET
# -----------------------------------------

# X = Study hours
# Y = Actual examination marks

x_train = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                    2, 4, 6, 8, 10])

y_train = np.array([15, 25, 30, 42, 48, 55, 65, 70, 82, 88,
                    22, 38, 58, 75, 92])

# Number of training examples
m = len(x_train)

print("STUDENT MARKS PREDICTION MODEL")
print("--------------------------------")

print("Study Hours:", x_train)
print("Actual Marks:", y_train)
print("Number of training examples:", m)


# -----------------------------------------
# 2. VISUALIZE THE DATASET
# -----------------------------------------

plt.scatter(x_train, y_train, marker='x', c='red')

plt.title("Study Hours vs Exam Marks")
plt.xlabel("Study Hours")
plt.ylabel("Exam Marks")
plt.grid()

plt.show()


# -----------------------------------------
# 3. LINEAR REGRESSION MODEL
# -----------------------------------------

# Model equation: f(x) = wx + b

def predict(x, w, b):
    return w * x + b


# -----------------------------------------
# 4. COMPUTE COST FUNCTION
# -----------------------------------------

def compute_cost(x, y, w, b):

    total_cost = 0

    for i in range(len(x)):

        prediction = predict(x[i], w, b)

        error = prediction - y[i]

        cost = error ** 2

        total_cost = total_cost + cost

    total_cost = total_cost / (2 * len(x))

    return total_cost


# -----------------------------------------
# 5. COMPUTE GRADIENT
# -----------------------------------------

def compute_gradient(x, y, w, b):

    dj_dw = 0
    dj_db = 0

    m = len(x)

    for i in range(m):

        prediction = predict(x[i], w, b)

        error = prediction - y[i]

        dj_dw = dj_dw + (error * x[i])

        dj_db = dj_db + error

    dj_dw = dj_dw / m

    dj_db = dj_db / m

    return dj_dw, dj_db


# -----------------------------------------
# 6. GRADIENT DESCENT
# -----------------------------------------

def gradient_descent(x, y, w, b, alpha, iterations):

    cost_history = []

    for i in range(iterations):

        # Calculate gradients
        dj_dw, dj_db = compute_gradient(x, y, w, b)

        # Update parameters simultaneously
        w = w - alpha * dj_dw

        b = b - alpha * dj_db

        # Calculate and store cost
        cost = compute_cost(x, y, w, b)

        cost_history.append(cost)

        # Display cost after every 200 iterations
        if i % 200 == 0:

            print("Iteration:", i, "Cost:", round(cost, 4))

    return w, b, cost_history


# -----------------------------------------
# 7. TRAIN OUR MODEL
# -----------------------------------------

# Initialize parameters
initial_w = 0.0
initial_b = 0.0

# Learning settings
alpha = 0.01
iterations = 2000

print("\nTRAINING THE MODEL")
print("--------------------------------")

# Train the model using gradient descent
w, b, cost_history = gradient_descent(
    x_train,
    y_train,
    initial_w,
    initial_b,
    alpha,
    iterations
)

print("\nTRAINING COMPLETED")
print("--------------------------------")

print("Final weight (w):", round(w, 4))
print("Final bias (b):", round(b, 4))

print("Final cost:", round(cost_history[-1], 4))


# -----------------------------------------
# 8. PLOT THE TRAINED MODEL
# -----------------------------------------

predicted = predict(x_train, w, b)

plt.scatter(x_train, y_train, marker='x',
            c='red', label='Actual Marks')

plt.plot(x_train, predicted,
         c='blue', label='Regression Line')

plt.title("Linear Regression - Student Marks Prediction")
plt.xlabel("Study Hours")
plt.ylabel("Exam Marks")

plt.legend()
plt.grid()

plt.show()


# -----------------------------------------
# 9. DISPLAY COST REDUCTION
# -----------------------------------------

plt.plot(cost_history)

plt.title("Cost Reduction During Training")
plt.xlabel("Iterations")
plt.ylabel("Cost")

plt.grid()

plt.show()


# -----------------------------------------
# 10. MAKE NEW PREDICTIONS
# -----------------------------------------

print("\nSTUDENT MARKS PREDICTION")
print("--------------------------------")

hours = float(input("Enter study hours: "))

if hours < 0:
    print("Study hours cannot be negative.")

else:

    predicted_marks = predict(hours, w, b)

    print("Study Hours:", hours)

    print("Predicted Marks:", round(predicted_marks, 2))

    if predicted_marks > 100:
        print("Note: Prediction is above the 100-mark exam scale.")

    elif predicted_marks < 0:
        print("Note: Prediction is below zero.")

    else:
        print("Prediction is within the 0-100 mark range.")
