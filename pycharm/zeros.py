import numpy as np

data = np.array([[[1, 2],
                  [3, 4]],

                 [[5, 6],
                  [7, 8]]], dtype=int)

print(data)
print(data.dtype)

data = np.array([[[1, 2]
                  , [3, 4]]])

print(data)

data3d = np.zeros(((2,3,6)))

print(data3d)

data2d = np.ones((2,3))
\
print(data2d)