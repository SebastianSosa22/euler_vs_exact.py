import numpy as np

# 1. Definición de la EDO: dy/dt = f(t, y)


def f(t, y):
    return y * (1 - y)

# 2. Solución Exacta (Analítica)


def exact_sol(t):
    return np.exp(t) / (1 + np.exp(t))


# 3. Parámetros
t0, tn = 0, 1
h = 0.2
y_euler = 0.5  # Condición inicial

print(f"{'t':>5} | {'Euler':>10} | {'Exacta':>10} | {'Error':>10}")
print("-" * 45)

t = t0
while t <= tn:
    y_true = exact_sol(t)
    error = abs(y_true - y_euler)

    print(f"{t:5.1f} | {y_euler:10.4f} | {y_true:10.4f} | {y_error:10.4f}")

    # Paso de Euler
    y_euler = y_euler + h * f(t, y_euler)
    t = round(t + h, 2)
