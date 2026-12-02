import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-5, 6)
y = x**2 + np.cos(x)*10

fig, ax = plt.subplots()
minpnt = np.argmin(y)
ax.plot(x,y, 'o-', color='purple', markersize = 15)
ax.annotate('Minimum',(x[minpnt], y[minpnt]), arrowprops=dict(color='purple', arrowstyle='wedge'), xytext = (0,25), ha='center') 

ax.set_xlabel('x')
ax.set_ylabel('f(x) = x^2 + 10cos(x)')
plt.show()