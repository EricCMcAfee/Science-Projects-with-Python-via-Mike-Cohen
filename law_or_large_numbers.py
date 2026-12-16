#Import libraries
import numpy as np
import matplotlib.pyplot as plt

#Create population of numbers using logspace
population_size = int(2.3e5)
population = 1 / np.logspace(-3, 1,population_size)
skip = int(1e3)

#Pull a sample of 250 individuals from the population and plot
sample = np.random.choice(population, size = 250, replace = False)
plt.plot(sample, 'o')
plt.show()