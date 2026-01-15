import random

"""
Module to simulate the probability of forming a triangle from two random cuts
on a stick.
"""

def generate_random_numbers():
    """
    Generate two random numbers between 0 and 1.
    Returns:
        tuple: A tuple containing two random float numbers between 0 and 1.
    """
    return random.random(), random.random()

def forms_triangle(a, b):
    """
    Check if two numbers can form the sides of a triangle where a third side
    added to the two sums to 1.
    
    Args:
        a (float): First random number.
        b (float): Second random number.
    
    Returns:
        bool: True if a triangle can be formed, False otherwise.
    """
    l1 = min(a, b)
    l2 = max(a, b) - l1
    l3 = 1.0 - l1 - l2
    return max(l1, l2, l3) < 0.5

if __name__ == "__main__":
    triangles = 0
    repeats = 100000000
    for n in range(repeats):
        if n % (repeats // 100) == 0:
            print(f"Progress: {n / repeats * 100:.0f}%", end="\r")
        num1, num2 = generate_random_numbers()
        if forms_triangle(num1, num2):
            triangles += 1
    print(f"% triangles formed: {triangles / repeats * 100:.2f}%")

