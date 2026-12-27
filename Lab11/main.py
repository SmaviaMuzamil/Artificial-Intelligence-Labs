import numpy as np
import matplotlib.pyplot as plt
import math

# ==========================================
# 1. LOAD DATASET
# ==========================================

def load_data(filename):
    data = np.loadtxt(filename, delimiter=',')
    X = data[:, :2]
    y = data[:, 2]
    return X, y


# ==========================================
# 2. SIGMOID FUNCTION - EXERCISE 1
# ==========================================

def sigmoid(z):
    g = 1 / (1 + np.exp(-z))
    return g


# ==========================================
# 3. COST FUNCTION - EXERCISE 2
# ==========================================

def compute_cost(X, y, w, b, *argv):

    m, n = X.shape
    z = np.zeros(m)

    for i in range(m):
        z[i] = np.dot(w, X[i]) + b

    g = sigmoid(z)

    loss = (-y * np.log(g)) - ((1-y) * np.log(1-g))

    total_cost = np.sum(loss) / m

    return total_cost


# ==========================================
# 4. GRADIENT FUNCTION - EXERCISE 3
# ==========================================

def compute_gradient(X, y, w, b, *argv):

    m, n = X.shape

    dj_dw = np.zeros(w.shape)
    dj_db = 0.

    z = np.zeros(m)

    for i in range(m):
        z[i] = np.dot(w, X[i]) + b

    f = sigmoid(z)

    dj_db = np.sum(f-y) / m

    for i in range(w.shape[0]):
        dj_dw[i] = np.sum((f-y) * X[:, i]) / m

    return dj_db, dj_dw


# ==========================================
# 5. GRADIENT DESCENT
# ==========================================

def gradient_descent(X, y, w_in, b_in,
                     cost_function, gradient_function,
                     alpha, num_iters, lambda_):

    m = len(X)

    J_history = []
    w_history = []

    for i in range(num_iters):

        dj_db, dj_dw = gradient_function(
            X, y, w_in, b_in, lambda_
        )

        w_in = w_in - alpha * dj_dw
        b_in = b_in - alpha * dj_db

        if i < 100000:
            cost = cost_function(
                X, y, w_in, b_in, lambda_
            )
            J_history.append(cost)

        if i % math.ceil(num_iters/10) == 0 or i == (num_iters-1):
            w_history.append(w_in.copy())
            print(f"Iteration {i:4}: Cost {float(J_history[-1]):8.2f}")

    return w_in, b_in, J_history, w_history


# ==========================================
# 6. PREDICTION FUNCTION - EXERCISE 4
# ==========================================

def predict(X, w, b):

    m, n = X.shape
    p = np.zeros(m)

    z = np.zeros(m)

    for i in range(m):
        z[i] = np.dot(w, X[i]) + b

    f = sigmoid(z)

    p = np.where(f >= 0.5, 1, 0)

    return p


# ==========================================
# 7. PLOT DATA
# ==========================================

def plot_data(X, y, pos_label, neg_label):

    positive = y == 1
    negative = y == 0

    plt.scatter(
        X[positive, 0],
        X[positive, 1],
        marker='+',
        label=pos_label
    )

    plt.scatter(
        X[negative, 0],
        X[negative, 1],
        marker='o',
        label=neg_label
    )


# ==========================================
# 8. FEATURE MAPPING
# ==========================================

def map_feature(X1, X2):

    degree = 6
    result = []

    for i in range(1, degree + 1):
        for j in range(i + 1):

            result.append(
                (X1 ** (i-j)) * (X2 ** j)
            )

    return np.stack(result, axis=1)


# ==========================================
# 9. DECISION BOUNDARY
# ==========================================

def plot_decision_boundary(w, b, X, y):

    x1_min, x1_max = X[:, 0].min(), X[:, 0].max()
    x2_min, x2_max = X[:, 1].min(), X[:, 1].max()

    xx1, xx2 = np.meshgrid(
        np.linspace(x1_min, x1_max, 100),
        np.linspace(x2_min, x2_max, 100)
    )

    points = np.c_[xx1.ravel(), xx2.ravel()]

    if len(w) > 2:
        points = map_feature(points[:, 0], points[:, 1])

    predictions = predict(points, w, b)

    predictions = predictions.reshape(xx1.shape)

    plot_data(X, y, "y=1", "y=0")

    plt.contour(
        xx1, xx2, predictions,
        levels=[0.5]
    )


# ==========================================
# 10. REGULARIZED COST - EXERCISE 5
# ==========================================

def compute_cost_reg(X, y, w, b, lambda_=1):

    m, n = X.shape

    cost_without_reg = compute_cost(X, y, w, b)

    reg_cost = lambda_ * (1/(2*m)) * np.sum(np.square(w))

    total_cost = cost_without_reg + reg_cost

    return total_cost


# ==========================================
# 11. REGULARIZED GRADIENT - EXERCISE 6
# ==========================================

def compute_gradient_reg(X, y, w, b, lambda_=1):

    m, n = X.shape

    dj_db, dj_dw = compute_gradient(X, y, w, b)

    for i in range(w.shape[0]):
        dj_dw[i] += lambda_/m * w[i]

    return dj_db, dj_dw


# ==========================================
# 12. LOGISTIC REGRESSION
# UNIVERSITY ADMISSION
# ==========================================

print("\n========== LOGISTIC REGRESSION ==========")

X_train, y_train = load_data("data/ex2data1.txt")

print("X_train shape:", X_train.shape)
print("y_train shape:", y_train.shape)
print("Training examples:", len(y_train))

plot_data(
    X_train, y_train,
    pos_label="Admitted",
    neg_label="Not admitted"
)

plt.ylabel("Exam 2 score")
plt.xlabel("Exam 1 score")
plt.title("University Admission Data")
plt.legend(loc="upper right")
plt.show()


# Initial parameters

m, n = X_train.shape

initial_w = np.zeros(n)
initial_b = 0.

cost = compute_cost(
    X_train, y_train, initial_w, initial_b
)

print("\nInitial Cost:", cost)


# Calculate gradient

dj_db, dj_dw = compute_gradient(
    X_train, y_train, initial_w, initial_b
)

print("\nInitial Gradient:")
print("dj_db:", dj_db)
print("dj_dw:", dj_dw)


# Gradient descent

np.random.seed(1)

initial_w = 0.01 * (np.random.rand(2) - 0.5)
initial_b = -8

iterations = 10000
alpha = 0.001

w, b, J_history, _ = gradient_descent(
    X_train, y_train,
    initial_w, initial_b,
    compute_cost, compute_gradient,
    alpha, iterations, 0
)

print("\nLearned weights:", w)
print("Learned bias:", b)


# Decision boundary

plot_decision_boundary(w, b, X_train, y_train)

plt.ylabel("Exam 2 score")
plt.xlabel("Exam 1 score")
plt.title("Logistic Regression Decision Boundary")
plt.legend(loc="upper right")
plt.show()


# Calculate accuracy

p = predict(X_train, w, b)

print(
    "\nTrain Accuracy: %f" %
    (np.mean(p == y_train) * 100)
)


# ==========================================
# 13. REGULARIZED LOGISTIC REGRESSION
# MICROCHIP QUALITY ASSURANCE
# ==========================================

print("\n========== REGULARIZED LOGISTIC REGRESSION ==========")

X_train, y_train = load_data("data/ex2data2.txt")

print("X_train shape:", X_train.shape)
print("y_train shape:", y_train.shape)
print("Training examples:", len(y_train))


# Visualize data

plot_data(
    X_train, y_train,
    pos_label="Accepted",
    neg_label="Rejected"
)

plt.ylabel("Microchip Test 2")
plt.xlabel("Microchip Test 1")
plt.title("Microchip Quality Assurance Data")
plt.legend(loc="upper right")
plt.show()


# Feature mapping

X_mapped = map_feature(
    X_train[:, 0],
    X_train[:, 1]
)

print("\nOriginal shape:", X_train.shape)
print("Shape after feature mapping:", X_mapped.shape)


# Regularized cost

np.random.seed(1)

initial_w = np.random.rand(X_mapped.shape[1]) - 0.5
initial_b = 0.5

lambda_ = 0.5

cost = compute_cost_reg(
    X_mapped, y_train,
    initial_w, initial_b, lambda_
)

print("\nRegularized Cost:", cost)


# Regularized gradient

dj_db, dj_dw = compute_gradient_reg(
    X_mapped, y_train,
    initial_w, initial_b, lambda_
)

print("\nRegularized Gradient:")
print("dj_db:", dj_db)
print("First four dj_dw:", dj_dw[:4])


# Regularized gradient descent

np.random.seed(1)

initial_w = np.random.rand(X_mapped.shape[1]) - 0.5
initial_b = 1.

lambda_ = 0.01

iterations = 10000
alpha = 0.01

w, b, J_history, _ = gradient_descent(
    X_mapped, y_train,
    initial_w, initial_b,
    compute_cost_reg, compute_gradient_reg,
    alpha, iterations, lambda_
)

print("\nLearned weights shape:", w.shape)
print("Learned bias:", b)


# Nonlinear decision boundary

plot_decision_boundary(w, b, X_mapped, y_train)

plt.ylabel("Microchip Test 2")
plt.xlabel("Microchip Test 1")
plt.title("Regularized Logistic Regression")
plt.legend(loc="upper right")
plt.show()


# Final accuracy

p = predict(X_mapped, w, b)

print(
    "\nRegularized Train Accuracy: %f" %
    (np.mean(p == y_train) * 100)
)