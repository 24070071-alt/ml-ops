import numpy as np 
from sklearn.linear_model import LinearRegression 
model = LinearRegression() 
X = np.array([[1], [2], [3], [4], [5]]) 
y = np.array([2, 4, 6, 8, 10]) 
model.fit(X, y) 
print("Model trained successfully!") 
print("Prediction:", model.predict([[6]])) 
