import numpy as np
import matplotlib.pyplot as plt

# Define matrices
A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[7, 8],
              [9, 10],
              [11, 12]])

# Matrix multiplication
C = np.dot(A, B)

# Function to plot matrix
def plot_matrix(matrix, title, subplot_pos):
    plt.subplot(1, 3, subplot_pos)
    plt.imshow(matrix, cmap='viridis')
    plt.colorbar()
    plt.title(title)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            plt.text(j, i, matrix[i, j], ha='center', va='center', color='white')

plt.figure(figsize=(10,4))

plot_matrix(A, "Matrix A", 1)
plot_matrix(B, "Matrix B", 2)
plot_matrix(C, "A × B Result", 3)

plt.tight_layout()
plt.show()