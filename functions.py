# Завдання 1
def square(x):
    return x * x


# Завдання 2
def hello():
    print("hello world")


# Завдання 3
def sum_numbers(a, b):
    return a + b


# Завдання 4
def average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


# Завдання 5
def power(x, n=2):
    return x ** n


# Завдання 6
def rectangle_area(width, height):
    return width * height


# Завдання 7
def max_number(a, b):
    if a >= b:
        return a
    return b


if __name__ == "__main__":
    print(square(5))                 
    hello()                           
    print(sum_numbers(3, 7))          
    print(average([1, 2, 3, 4, 5]))   
    print(power(4))                   
    print(power(2, 3))                
    print(rectangle_area(4, 6))       
    print(max_number(10, 5))          
