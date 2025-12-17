import math

print(" - IMPLEMENTASI METODE 1: BISECTION (METODE TERTUTUP) -")

def f(x):
    return x**3 - x - 2

# Parameter soal
a = 1.0
b = 2.0
tol = 1e-4
max_iter = 100

fa = f(a)
fb = f(b)

if fa * fb > 0:
    print("Interval tidak mengapit akar (tanda f(a) dan f(b) sama).")
else:
    print(f"f(a) = f({a}) = {fa:.6f}")
    print(f"f(b) = f({b}) = {fb:.6f}\n")

    print(f"{'i':<3} | {'a':<10} | {'b':<10} | {'c':<10} | {'f(c)':<12} | {'error':<12}")
    print("-" * 70)

    c = None
    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        error = (b - a) / 2

        print(f"{i:<3} | {a:<10.6f} | {b:<10.6f} | {c:<10.6f} | {fc:<12.6f} | {error:<12.6f}")

        if abs(fc) < tol or error < tol:
            print("\n - HASIL AKHIR -")
            print(f"Akar hampiran = {c:.6f}")
            print(f"f(akar) = {fc:.6e}")
            print(f"Iterasi = {i}")
            break

        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
