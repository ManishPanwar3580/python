import numpy as np
mat = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print(mat[1,2])      # single element
print(mat[0,:])      # first row
print(mat[:,1])      # second column
print(mat[0:2,0:2])  # top-left block
print(mat[::2,::2])  # every second element in both dimensions
