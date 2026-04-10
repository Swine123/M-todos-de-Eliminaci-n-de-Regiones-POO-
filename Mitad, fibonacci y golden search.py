import math
import matplotlib.pyplot as plt

class Optimizador:
    def __init__(self, f, a, b, tol):
        self.f = f
        self.a = a
        self.b = b
        self.tol = tol
        self.puntos = []
        self.evaluaciones = 0

    def evaluar(self, x):
        self.evaluaciones += 1
        return self.f(x)

    def optimizar(self):
        pass


class IntervalHalving(Optimizador):

    def optimizar(self):
        a, b = self.a, self.b

        while abs(b - a) > self.tol:
            xm = (a + b) / 2
            x1 = a + (b - a) / 4
            x2 = b - (b - a) / 4

            f1 = self.evaluar(x1)
            fm = self.evaluar(xm)
            f2 = self.evaluar(x2)

            self.puntos.append(xm)

            if f1 < fm:
                b = xm
            elif f2 < fm:
                a = xm
            else:
                a = x1
                b = x2

        return (a + b) / 2


class FibonacciSearch(Optimizador):

    def fibonacci(self, n):
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(n - 1):
            a, b = b, a + b
        return b

    def optimizar(self):
        a, b = self.a, self.b

        n = 1
        while self.fibonacci(n) < (b - a) / self.tol:
            n += 1

        for k in range(1, n):
            ratio = self.fibonacci(n - k) / self.fibonacci(n - k + 1)

            x1 = a + (1 - ratio) * (b - a)
            x2 = a + ratio * (b - a)

            f1 = self.evaluar(x1)
            f2 = self.evaluar(x2)

            self.puntos.append((a + b) / 2)

            if f1 < f2:
                b = x2
            else:
                a = x1

        return (a + b) / 2


class GoldenSection(Optimizador):

    def optimizar(self):
        a, b = self.a, self.b
        phi = (1 + math.sqrt(5)) / 2

        x1 = b - (b - a) / phi
        x2 = a + (b - a) / phi

        f1 = self.evaluar(x1)
        f2 = self.evaluar(x2)

        while abs(b - a) > self.tol:
            self.puntos.append((a + b) / 2)

            if f1 < f2:
                b = x2
                x2 = x1
                f2 = f1
                x1 = b - (b - a) / phi
                f1 = self.evaluar(x1)
            else:
                a = x1
                x1 = x2
                f1 = f2
                x2 = a + (b - a) / phi
                f2 = self.evaluar(x2)

        return (a + b) / 2


funciones = [
    ("x^2 + 54/x", lambda x: x**2 + 54/x, 0.1, 10),
    ("x^4 + x^2 - 33", lambda x: x**4 + x**2 - 33, -2.5, 2.5),
    ("3x^4 - 8x^3 - 6x^2 + 12x", lambda x: 3*x**4 - 8*x**3 - 6*x**2 + 12*x, -1.5, 3)
]

precisiones = [0.01] 


for nombre, f, a, b in funciones:

    print("\nFuncion:", nombre)

    plt.figure()

    for tol in precisiones:

        h = IntervalHalving(f, a, b, tol)
        fib = FibonacciSearch(f, a, b, tol)
        g = GoldenSection(f, a, b, tol)

        r1 = h.optimizar()
        r2 = fib.optimizar()
        r3 = g.optimizar()

        print("Halving ->", round(r1, 5), "eval:", h.evaluaciones)
        print("Fibonacci ->", round(r2, 5), "eval:", fib.evaluaciones)
        print("Golden ->", round(r3, 5), "eval:", g.evaluaciones)

        plt.plot(h.puntos, label="Halving")
        plt.plot(fib.puntos, label="Fibonacci")
        plt.plot(g.puntos, label="Golden")

    plt.title(nombre)
    plt.xlabel("Iteraciones")
    plt.ylabel("x")
    plt.legend()
    plt.show()