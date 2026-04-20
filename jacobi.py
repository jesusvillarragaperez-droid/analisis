# Método de Jacobi SIN numpy

def jacobi(A, b, x0, tol):
    n = len(b)
    x = x0[:]
    iter_count = 0
    diff = float('inf')

    print("\nIteración | ", end="")
    for i in range(n):
        print(f"x{i+1} | ", end="")
    print("Diferencia")

    while diff > tol:
        x_new = [0]*n

        for i in range(n):
            suma = 0
            for j in range(n):
                if j != i:
                    suma += A[i][j] * x[j]
            x_new[i] = (b[i] - suma) / A[i][i]

        diff = max(abs(x_new[i] - x[i]) for i in range(n))
        x = x_new[:]
        iter_count += 1

        print(f"{iter_count:<10} | ", end="")
        for val in x:
            print(f"{val:.6f} | ", end="")
        print(f"{diff:.6f}")

    print("\nSolución aproximada:")
    print(x)

A = [[6,1,1],
     [1,6,2],
     [1,6,-6]]

b = [9,15,-3]
x0 = [0,0,0]
tol = 0.01

jacobi(A, b, x0, tol)