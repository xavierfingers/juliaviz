import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(-1.5, 1.5, 800)
y = np.linspace(1.5, -1.5, 800)
X,Y  = np.meshgrid(x,y)
Z = X + 1j * Y
w = input("Enter real number: ")
d = input("Enter imag number: ")
iters = int(input("Enter iterations: "))
def main(m, zg, c):
 z = zg.copy()
 output = np.zeros(zg.shape)
 for i in range(m):
  mask = np.abs(z) <= 2
  z[mask] = z[mask] ** 2 + c
  output[mask] = i
 return output
result = main(iters, Z, float(w)  + (float(d) * 1j))
plt.imshow(result, cmap="twilight_shifted")
plt.show()