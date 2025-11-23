import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y, label='Sine Function')

plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Sine Function Plot')

plt.legend()

plt.show()

