import sympy as sp

''' ej1 '''
x = sp.symbols('x')
f = (x**3 + 2)/3
y = sp.diff(f, x)
print("uno.uno")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()

''' ej2 '''
x = sp.symbols('x')
f = (x+1)/(x-1)
y = sp.diff(f, x)
print("uno.dos")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()

''' ej3 '''
x = sp.symbols('x')
f = (x)**(1/2)
y = sp.diff(f, x)
print("uno.tres")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()

''' ej4 '''
x = sp.symbols('x')
f = 5/x**5
y = sp.diff(f, x)
print("uno.cuatro")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()

''' ej5 '''
x = sp.symbols('x')
f = (x**2-2*x+3)**(1/2)
y = sp.diff(f, x)
print("uno.cinco")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()

''' ej6 '''
x = sp.symbols('x')
f = 1/3*x**2
y = sp.diff(f, x)
print("uno.seis")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()

''' ej7 '''
x = sp.symbols('x')
f = 5/x**5+3/x**2
y = sp.diff(f, x)
print("uno.siete")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()

''' ej8 '''
x = sp.symbols('x')
f = (x**2-2*x+3)**(1/5)
y = sp.diff(f, x)
print("uno.ocho")
print(f"f(x): {f}")
print(f"f'(x): {y}")
print()


'''2'''
import numpy as np
n = [3,3,3,4,4,5,3,4,5,5,4,3,3,2,2,2,2,1,3,3,4,5,5,3,4,5,5,5,5,5]

promedio = np.mean(n)
varianza = np.var(n)
desviacion = np.std(n)

print("dos")
print(f"promedio: {promedio:.4f}")
print(f"varianza: {varianza:.4f}")
print(f"desviacion estandar: {desviacion:.4f}")
print()



import matplotlib.pyplot as plt

x = np.linspace(0, 2, 400)
y = np.piecewise(x, 
    [(x >= 0) & (x <= 1), (x > 1) & (x <= 2)], 
    [lambda x: x, lambda x: 0.5]              
)

plt.figure(figsize=(8, 5))
plt.plot(x, y, label='funcion por partes', color='red', linewidth=2)
plt.scatter([0], [0], s=50, color='red', marker='o', edgecolors='black', zorder=5)
plt.scatter([1], [1], s=50, color='red', marker='o', edgecolors='black', zorder=5)
plt.scatter([2], [0.5], s=50, color='red', marker='o', edgecolors='black', zorder=5)
plt.scatter([1], [0.5], s=50, color='white', marker='o', edgecolors='black', zorder=5)
plt.title("3 Grafica de funcion")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.show()


x = np.linspace(0, 3, 400) 
y = np.piecewise(x, 
    [(x >= 0) & (x <= 3)], 
    [lambda x: x**2]              
)

plt.figure(figsize=(8, 5))
plt.plot(x, y, label='f(x) = x²', color='red', linewidth=2)
plt.scatter([0], [0], s=50, color='red', marker='o', edgecolors='black', zorder=5)
plt.scatter([3], [9], s=50, color='red', marker='o', edgecolors='black', zorder=5)

plt.title("4 grafica de funcion")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.show()

'''5'''
x = sp.symbols('x')
f = x / 2
res = sp.integrate(f, (x, 0, 2))
print(f"La integral definida de {f} de 0 a 2 es: {res}")

x = sp.symbols('x')
f = (x-4)**2/72
res = sp.integrate(f, (x, 4, 10))
print(f"La integral definida de {f} de 4 a 10 es: {res}")


x = sp.symbols('x')
f = 3 * sp.exp(-3 * x)
res = sp.integrate(f, (x, 0, 5))
print(f"La integral definida de {f} de 0 a 5 es: {res}")


x = sp.symbols('x')
f = 1/10
res = sp.integrate(f, (x, 10, 20))
print(f"La integral definida de {f} de 10 a 20 es: {res}")

