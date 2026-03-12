"""
Función ReLU (Rectified Linear Unit) es una función de activación comúnmente utilizada en redes neuronales. 
Se define como:
ReLU(x) = max(0, x)
Esto significa que si el valor de entrada x es menor que 0, la salida será 0, y si x es mayor o igual a 0, 
la salida será igual a x.

"""

#Importar librerías necesarias
import numpy as np
import matplotlib.pyplot as plt

#Definir la función ReLU
def ReLU(X):
    return np.maximum(0, X)

#Generar un rango de valores para x y calcular ReLU(x)
x = np.linspace(-5, 5,100)
y = ReLU(x)
plt.plot(x, y)
plt.title("Función ReLU")
plt.xlabel("x")
plt.ylabel("ReLU(x)")
plt.grid(True)
plt.show()