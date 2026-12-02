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