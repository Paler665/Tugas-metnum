def g1(x,y): return 10.0/(x+y)
def g2(x,y): return 57.0/(1+3.0*x*y)

x, y = 1.5, 3.5
eps = 1e-6
max_iter = 200

for k in range(1, max_iter+1):
    x_new = g1(x, y)            
    y_new = g2(x_new, y)        
    dx, dy = abs(x_new - x), abs(y_new - y)

    print(f"iter {k:2d}: x = {x_new:.12f}, y = {y_new:.12f}, |dx| = {dx:.6e}, |dy| = {dy:.6e}")

    if max(dx, dy) < eps:
        print(f"Konvergen setelah {k} iterasi.")
        x, y = x_new, y_new
        break

    x, y = x_new, y_new
else:
    print("Tidak konvergen dalam batas iterasi.")
