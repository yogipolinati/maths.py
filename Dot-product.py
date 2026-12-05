# Dot product in vectors
def dot_product():
    
    vector1 = input("Enter the first vector (comma-separated): ")
    vector1 = [float(x) for x in vector1.split(",")]

    
    vector2 = input("Enter the second vector (comma-separated): ")
    vector2 = [float(x) for x in vector2.split(",")]

    
    if len(vector1) != len(vector2):
        print("Error: Vectors must be of the same length.")
        return


    dot_product_result = sum(a * b for a, b in zip(vector1, vector2))

    # Print the result
    print(f"The dot product of {vector1} and {vector2} is: {dot_product_result}")

# Cross product in vectors
def cross_product():
    vector1 = input("Enter the first vector (comma-separated, 3D): ")
    vector1 = [float(x) for x in vector1.split(",")]

    
    vector2 = input("Enter the second vector (comma-separated, 3D): ")
    vector2 = [float(x) for x in vector2.split(",")]

    
    if len(vector1) != 3 or len(vector2) != 3:
        print("Error: Both vectors must be 3-dimensional.")
        return

    
    cross_product_result = [
        vector1[1] * vector2[2] - vector1[2] * vector2[1],
        vector1[2] * vector2[0] - vector1[0] * vector2[2],
        vector1[0] * vector2[1] - vector1[1] * vector2[0]
    ]

    
    print(f"The cross product of {vector1} and {vector2} is: {cross_product_result}")
# Magnitude of a vector
def Magnitude():
    vector = input("Enter the vector (comma-separated): ")
    vector = [float(x) for x in vector.split(",")]

    
    magnitude_result = sum(x ** 2 for x in vector) ** 0.5

    
    print(f"The magnitude of {vector} is: {magnitude_result}")