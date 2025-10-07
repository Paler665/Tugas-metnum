def f(x):
    return x**3 - 4*x - 9

x0 = 2
x1 = 3
eps = 1e-6
max_iter = 100

print("Iter |      x0      |      x1      |     x2(new)    |     f(x2)     ")

for i in range(max_iter):
    f0 = f(x0)
    f1 = f(x1)

    if f1 - f0 == 0:
        print("Error: pembagian nol pada iterasi", i)
        break

    x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
    f2 = f(x2)

    print(f"{i+1:4d} | {x0:12.6f} | {x1:12.6f} | {x2:12.6f} | {f2:12.6f}")

    if abs(x2 - x1) < eps:
        print(f"\nKonvergen setelah {i+1} iterasi: x ≈ {x2:.6f}")
        break

    x0, x1 = x1, x2
else:
    print("Tidak konvergen dalam batas iterasi")
