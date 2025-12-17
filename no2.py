import math

print(" - IMPLEMENTASI METODE 2: NEWTON-RAPHSON (METODE TERBUKA) -")

def f(x):
    return math.cos(x) - x

def df(x):
    return -math.sin(x) - 1

# Parameter soal
x = 1.0       # x0
tol = 1e-6
max_iter = 50

print(f"{'i':<3} | {'x_n':<12} | {'f(x_n)':<14} | {'f\'(x_n)':<14} | {'x_(n+1)':<12} | {'|Δx|':<12}")
print("-" * 85)

for i in range(1, max_iter + 1):
    fx = f(x)
    dfx = df(x)

    if dfx == 0:
        print("Turunan nol, metode gagal.")
        break

    x_new = x - fx / dfx
    err = abs(x_new - x)

    print(f"{i:<3} | {x:<12.6f} | {fx:<14.6f} | {dfx:<14.6f} | {x_new:<12.6f} | {err:<12.6e}")

    if err < tol or abs(f(x_new)) < tol:
        print("\n - HASIL AKHIR -")
        print(f"Akar hampiran = {x_new:.9f}")
        print(f"f(akar) = {f(x_new):.3e}")
        print(f"Iterasi = {i}")
        break

    x = x_new
