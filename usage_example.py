import numpy as np
import barca_is_better_than_real as barca

x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
y = np.zeros_like(x)

# f90wrap exposes the Fortran module as a class: barca.example_mod
# square_array is an in-place subroutine: pass x, y (output), and n
barca.example_mod.square_array(x, y, len(x))

print("Input:  ", x)
print("Squared:", y)
# Output:
# Input:   [1. 2. 3. 4. 5.]
# Squared: [ 1.  4.  9. 16. 25.]
