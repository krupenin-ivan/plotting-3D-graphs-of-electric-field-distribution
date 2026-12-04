import matplotlib
matplotlib.use("TkAgg")
import numpy as np
import matplotlib.pyplot as plt 

data = np.zeros((141, 101, 121))



data[0, :, :] = 1
data[-1, :, :] = 1



print(data.max())

d = 1.0
t = 0.001

while d >= t:
    data1 = data.copy()

    data[1:-1, 1:-1, 1:-1] = (
        data[0:-2, 1:-1, 1:-1] +
        data[2:, 1:-1, 1:-1] +
        data[1:-1, 0:-2, 1:-1] +
        data[1:-1, 2:, 1:-1] +
        data[1:-1, 1:-1, 0:-2] +
        data[1:-1, 1:-1, 2:]
    ) / 6.0

    d = np.abs(data - data1).max()

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

Y, Z = np.meshgrid(np.arange(data.shape[1]),
                   np.arange(data.shape[2]), 
                   indexing='ij')

surf = None
for i in range(0, data.shape[0], 10):
    surf = ax.plot_surface(Z, Y, data[i, :, :], cmap = 'viridis', rstride=2, cstride=2, linewidth=0, antialiased=True, alpha=0.4)


ax.set_xlabel('Z (axiz 2)')
ax.set_ylabel('Y (axiz 1)')
ax.set_zlabel('value')
ax.set_title('3D laplace graphs')

fig.colorbar(surf, ax=ax, shrink=0.6, label='value')

plt.show()





