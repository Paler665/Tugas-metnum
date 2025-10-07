import numpy as np

def f1(x, y):
    return x**2 + x*y - 10

def f2(x, y):
    return y + 3*x*y**2 - 57

def J(x, y):
    return np.array([
        [2*x + y, x],
        [3*y**2, 1 + 6*x*y]
    ])

# Tebakan awal
x, y = 1.5, 3.5
eps = 1e-6
max_iter = 100
for i in range(max_iter):
    F = np.array([f1(x, y), f2(x, y)])
    J_inv = np.linalg.inv(J(x, y))
    delta = np.dot(J_inv, F)
    x_new, y_new = np.array([x, y]) - delta

    if np.linalg.norm([x_new - x, y_new - y], ord=2) < eps:
        x, y = x_new, y_new
        print(f"Konvergen setelah {i+1} iterasi.")
        break

    x, y = x_new, y_new

print(f"Hasil akhir: x = {x:.6f}, y = {y:.6f}")
