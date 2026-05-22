import numpy as np

data = np.array([[1,2,3]
                 ,[4,5,6]
                 ,[7,8,9]])

print(data.shape)

print(data[1,1])

data = np.array([[1,2,3]
                 ,[4,5,6]])

print(data[:,1])

data = np.zeros(5)

print(data)