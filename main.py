import pyopencl as cl
import pyopencl.array as clarr
import numpy as np
import matplotlib.pyplot as plt
ctx = cl.create_some_context()
queue = cl.CommandQueue(ctx)
x = np.linspace(-1.5, 1.5, 800)
y = np.linspace(1.5, -1.5, 800)
x = clarr.to_device(queue, x)
y = clarr.to_device(queue, y)
X,Y  = np.meshgrid(x.get(),y.get())
X,Y =  clarr.to_device(queue, X), clarr.to_device(queue, Y)
Z = (X.get() + 1j * Y.get())
Z = clarr.to_device(queue, Z)
w = input("Enter real number: ")
d = input("Enter imag number: ")
iters = int(input("Enter iterations: "))
def main(m, zg, c):
 z = zg.copy()
 output = np.zeros(zg.shape)
 output = clarr.to_device(queue, output)
 for i in range(m):
  mask = np.abs(z) <= 2
  z[mask] = z[mask] ** 2 + c
  output[mask] = i
 return output
result = main(iters, Z.get(), complex(float(w), float(d)))
plt.imshow(result, cmap="twilight_shifted")
plt.show()