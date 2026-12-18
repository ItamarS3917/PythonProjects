import matplotlib.pyplot as plt

# Points [error, error per epoch]
points = [
    [30, 0.0003169], [64, 0.0001039], [114, 0.00005], [162, 0.0000327], [210, 0.0000241],
    [252, 0.0000194], [310, 0.0000153], [336, 0.0000139], [384, 0.0000119], [412, 0.000011],
    [435, 0.0000103], [460, 0.0000095], [492, 0.000009], [500, 0.0000088]
]

# Extract x and y coordinates from the points
x = [point[0] for point in points]
y = [point[1] for point in points]

# Plotting the points as a line and dots
plt.plot(x, y, '-o')

# Adding labels and title
plt.xlabel('Error')
plt.ylabel('Error per Epoch')
plt.title('Error vs. Error per Epoch')

# Displaying the plot
plt.show()
