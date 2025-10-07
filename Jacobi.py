def g1A(x, y):
    return 10 / (x + y)

def g2A(x, y):
    return 57 / (1 + 3 * x * y)

x = 1.5
y = 3.5
epsilon = 1e-6
max_iter = 1000

print(f"{'Iter':<5}{'x':>12}{'y':>12}{'Δx':>12}{'Δy':>12}")

for i in range(max_iter):
    x_new = g1A(x, y)
    y_new = g2A(x, y)

    dx = abs(x_new - x)
    dy = abs(y_new - y)

    print(f"{i+1:<5}{x_new:>12.6f}{y_new:>12.6f}{dx:>12.6f}{dy:>12.6f}")

    if dx < epsilon and dy < epsilon:
        print(f"\nKonvergen pada iterasi ke-{i+1}")
        break

    x, y = x_new, y_new

else:
    print("\n❌ Tidak konvergen dalam batas iterasi.")

print(f"\nHasil akhir: x = {x:.6f}, y = {y:.6f}")
