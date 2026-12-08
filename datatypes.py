print("Keerthi's code")
name="keerthi"
print(name)
print("Hello, " + name + "!")
print(f"Welcome {name}!")
age = 30
print(f"{name} is {age} years old.")
print(f"{name.upper()} is {age} years old.")
print(f"{name.lower()} is {age} years old.")
print(f"{name.title()} is {age} years old.")
print(f"{name.capitalize()} is {age} years old.")
print(f"{name} is {age + 5} years old in 5 years.")
print(f"{name} is {age - 5} years old 5 years ago.")
print(f"{name} is {age * 2} years old in double the age.")
print(f"{name} is {age / 2} years old in half the age.")
print(f"{name} is {age % 2} years old in modulo 2 age.")
print(f"{name} is {age ** 2} years old in square age.")
print(f"{name} is {age // 2} years old in integer division age.")
numbers = [1, 2, 3, 4, 5]
print(f"The sum of {numbers} is {sum(numbers)}.")
print(f"Average of {numbers} is {sum(numbers)/len(numbers)}")
#List comprehensions
#List the square of a number
squares = [x**2 for x in range(10)]
print(f"Squares of numbers from 0 to 9: {squares}")
#Calculate even numbers from 0 to 9
evens = [x for x in range(10) if x % 2 == 0]
print(f"Even numbers from 0 to 9: {evens}")
# Dictionary comprehensions
squares_dict = {x: x**2 for x in range(10)}
print(f"Squares of numbers from 0 to 9 as dictionary: {squares_dict}")
evens_dict = {x: x for x in range(10) if x % 2 == 0}
print(f"Even numbers from 0 to 9 as dictionary: {evens_dict}")
# Set comprehensions
squares_set = {x**2 for x in range(10)}
print(f"Squares of numbers from 0 to 9 as set: {squares_set}")
evens_set = {x for x in range(10) if x % 2 == 0}
print(f"Even numbers from 0 to 9 as set: {evens_set}")
# Generator expressions
squares_gen = (x**2 for x in range(10))
print(f"Squares of numbers from 0 to 9 as generator: {list(squares_gen)}")
evens_gen = (x for x in range(10) if x % 2 == 0)
print(f"Even numbers from 0 to 9 as generator: {list(evens_gen)}")
# Using f-strings for formatting
items = ["apple", "banana", "cherry"]
print(f"I have {len(items)} items: {', '.join(items)}")
# Complex expressions
x = 5
print(f"x squared is {x**2}, x cubed is {x**3}")
# Circle calculations and results
radius = 5
pi = 3.14159
area = pi * radius ** 2
circumference = 2 * pi * radius
print(f"Circle with radius {radius}:")
print(f"Area: {area:.2f}")
print(f"Circumference: {circumference:.2f}")
# Numbers with real and imaginary parts
complex_num = 3 + 4j
another_complex = complex(2, 5)  # 2 + 5j
print(complex_num.real)  # 3.0
print(complex_num.imag)  # 4.0
# Immutable version of set
frozen = frozenset([1, 2, 3, 4])
# frozen.add(5)  # This would raise an error
# Using type()
number = 42
print(type(number))           # <class 'int'>
print(type(number) == int)    # True
# Using isinstance() (preferred)
print(isinstance(number, int))     # True
print(isinstance(number, (int, float)))  # True (check multiple types)
# Using isinstance() with custom classes
class MyClass:
    pass
class AnotherClass:
    pass
my_instance = MyClass()
another_instance = AnotherClass()
print(isinstance(my_instance, MyClass))  # True
print(isinstance(another_instance, AnotherClass))  # True
print(isinstance(my_instance, (MyClass, AnotherClass)))  # True
print(isinstance(another_instance, (MyClass, AnotherClass)))  # True
# Using isinstance() with built-in types
print(isinstance(42, int))  # True
print(isinstance(3.14, float))  # True
print(isinstance("hello", str))  # True
print(isinstance([1, 2, 3], list))  # True
print(isinstance((1, 2, 3), tuple))  # True
print(isinstance({1, 2, 3}, set))  # True
print(isinstance({"key": "value"}, dict))  # True

# Using isinstance() with multiple types
print(isinstance(42, (int, float)))  # True
print(isinstance(3.14, (int, float)))  # True
print(isinstance("hello", (str, list)))  # True
print(isinstance([1, 2, 3], (list, tuple)))  # True
print(isinstance((1, 2, 3), (list, tuple)))  # True
print(isinstance({1, 2, 3}, (set, frozenset)))  # True
print(isinstance({"key": "value"}, (dict, list)))  # True
# Using isinstance() with custom classes and built-in types
print(isinstance(my_instance, (MyClass, AnotherClass, int)))  # True
print(isinstance(another_instance, (MyClass, AnotherClass, str)))  # True
print(isinstance(42, (MyClass, AnotherClass, int)))  # True
print(isinstance(3.14, (MyClass, AnotherClass, float)))  # True
print(isinstance("hello", (MyClass, AnotherClass, str)))  # True
print(isinstance([1, 2, 3], (MyClass, AnotherClass, list)))  # True
print(isinstance((1, 2, 3), (MyClass, AnotherClass, tuple)))  # True
print(isinstance({1, 2, 3}, (MyClass, AnotherClass, set)))  # True
print(isinstance({"key": "value"}, (MyClass, AnotherClass, dict)))  # True
# Using isinstance() with nested structures
nested_list = [[1, 2], [3, 4]]
print(isinstance(nested_list, list))  # True
nested_tuple = ((1, 2), (3, 4))
print(isinstance(nested_tuple, tuple))  # True
nested_set = {frozenset([1, 2]), frozenset([3, 4])}
print(isinstance(nested_set, set))  # True
nested_dict = {"a": [1, 2], "b": [3, 4]}
print(isinstance(nested_dict, dict))  # True
# Using isinstance() with nested structures and custom classes
class NestedClass:
    def __init__(self, value):
        self.value = value
nested_instance = NestedClass([1, 2, 3])
print(isinstance(nested_instance, NestedClass))  # True
print(isinstance(nested_instance.value, list))  # True
nested_instance2 = NestedClass({"key": "value"})
print(isinstance(nested_instance2, NestedClass))  # True
print(isinstance(nested_instance2.value, dict))  # True

# Using isinstance() with complex nested structures
complex_nested = {
    "list": [1, 2, 3],
    "tuple": (4, 5, 6),
    "set": {7, 8, 9},
}
print(isinstance(complex_nested, dict))  # True
print(isinstance(complex_nested["list"], list))  # True
print(isinstance(complex_nested["tuple"], tuple))  # True
print(isinstance(complex_nested["set"], set))  # True
#dictionaries employee management system
employee={"name":"Keerthi","age":30,"department":"Polymer","salary":50000}
print(f"Employee Name:{employee['name']}")
print(f"Employee Age:{employee['age']}")
print(f"Employee Department:{employee['department']}")
print(f"Employee Salary:{employee['salary']}")
# Adding a new key-value pair
employee["position"] = "Engineer"
print(f"Employee Position:{employee['position']}")
# Updating an existing key-value pair
employee["salary"] = 55000
print(f"Updated Employee Salary:{employee['salary']}")
salary=employee["salary"]
print(f"Employee New salary:{employee['salary']}")
print(employee)
print(employee.values())
#Iterating through the dictionary
for key, value in employee.items():
    print(f"{key}: {value}")
# Checking if a key exists
if "name" in employee:
    print(f"Employee Name: {employee['name']}")
else:
    print("Name key not found in employee dictionary.")
#Dictionary comprehensions
# Create a dictionary of squares
squares={x: x*2 for x in range(1,10)}
print(f"Squares of numbers from 1 to 9: {squares}")
# Create a dictionary of even numbers and their squares
evensquarenos=[i for i in range(1,11)]
print(f"the numbers are :{evensquarenos}")
evensquares={x: x**2 for x in evensquarenos if x % 2 == 0}
print(f"Even numbers and their squares: {evensquares}")
# Create a dictionary of odd numbers and their cubes
oddsquarenos=[i for i in range(1,11)]
print(f"the numbers are :{oddsquarenos}")
oddsquares={x: x**3 for x in oddsquarenos if x % 2 != 0}
print(f"Odd numbers and their cubes: {oddsquares}")
# Create a dictionary of numbers and their factorials
import math
factorials = {x: math.factorial(x) for x in range(1, 11)}
print(f"Factorials of numbers from 1 to 10: {factorials}")
# Create a dictionary of numbers and their squares
squares_dict = {x: x**2 for x in range(1, 11)}
print(f"Squares of numbers from 1 to 10: {squares_dict}")
# Create a dictionary of numbers and their cubes
cubes_dict = {x: x**3 for x in range(1, 11)}
print(f"Cubes of numbers from 1 to 10: {cubes_dict}")
# Create a dictionary of numbers and their square roots
import math
square_roots = {x: math.sqrt(x) for x in range(1, 11)}
print(f"Square roots of numbers from 1 to 10: {square_roots}")
# Create a dictionary of numbers and their logarithms
import math
logarithms = {x: math.log(x) for x in range(1, 11)}
print(f"Logarithms of numbers from 1 to 10: {logarithms}")
# Create a dictionary of numbers and their sine values
import math
sine_values = {x: math.sin(x) for x in range(1, 11)}
print(f"Sine values of numbers from 1 to 10: {sine_values}")
# Create a dictionary of numbers and their cosine values
import math
cosine_values = {x: math.cos(x) for x in range(1, 11)}
print(f"Cosine values of numbers from 1 to 10: {cosine_values}")
# Create a dictionary of numbers and their tangent values
import math
tangent_values = {x: math.tan(x) for x in range(1, 11)}
print(f"Tangent values of numbers from 1 to 10: {tangent_values}")
# Create a dictionary of numbers and their hyperbolic sine values
import math
hyperbolic_sine_values = {x: math.sinh(x) for x in range(1, 11)}
print(f"Hyperbolic sine values of numbers from 1 to 10: {hyperbolic_sine_values}")
# Create a dictionary of numbers and their hyperbolic cosine values
import math
hyperbolic_cosine_values = {x: math.cosh(x) for x in range(1, 11)}
print(f"Hyperbolic cosine values of numbers from 1 to 10: {hyperbolic_cosine_values}")
# Create a dictionary of numbers and their hyperbolic tangent values
import math
hyperbolic_tangent_values = {x: math.tanh(x) for x in range(1, 11)}
print(f"Hyperbolic tangent values of numbers from 1 to 10: {hyperbolic_tangent_values}")
# Create a dictionary of numbers and their exponential values
import math
exponential_values = {x: math.exp(x) for x in range(1, 11)}
print(f"Exponential values of numbers from 1 to 10: {exponential_values}")
# Create a dictionary of numbers and their logarithm base 10 values
import math
logarithm_base_10_values = {x: math.log10(x) for x in range(1, 11)}
print(f"Logarithm base 10 values of numbers from 1 to 10: {logarithm_base_10_values}")
# Create a dictionary of numbers and their logarithm base 2 values
import math
logarithm_base_2_values = {x: math.log2(x) for x in range(1, 11)}
print(f"Logarithm base 2 values of numbers from 1 to 10: {logarithm_base_2_values}")
# Create a dictionary of numbers and their factorials
import math
factorials = {x: math.factorial(x) for x in range(1, 11)}
print(f"Factorials of numbers from 1 to 10: {factorials}")
# Create a dictionary of numbers and their prime status
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
primes = {x: is_prime(x) for x in range(1, 21)}
print(f"Prime status of numbers from 1 to 20: {primes}")
# Create a dictionary of numbers and their Fibonacci values
# Create lists
fruits = ["apple", "banana", "cherry"]
vegetables = ["carrot", "broccoli", "spinach"]

#Accessing elements from lists
print(f"First fruit: {fruits[0]}")
print(f"Second vegetable: {vegetables[1]}")
# Slicing lists
print(f"First two fruits: {fruits[:2]}")
print(f"Last vegetable: {vegetables[-1]}")
# Concatenating lists
combined = fruits + vegetables
print(f"Combined list: {combined}")
# Repeating lists
repeated_fruits = fruits * 2
print(f"Repeated fruits: {repeated_fruits}")
# List comprehensions
squared_numbers = [x**2 for x in range(10)]
print(f"Squared numbers: {squared_numbers}")
even_numbers = [x for x in range(10) if x % 2 == 0]
print(f"Even numbers: {even_numbers}")
# Nested lists
nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f"Nested list: {nested_list}")
# Flattening a nested list
flattened = [item for sublist in nested_list for item in sublist]
print(f"Flattened list: {flattened}")
# List methods
fruits.append("orange")
print(f"After appending: {fruits}")
fruits.remove("banana")
print(f"After removing banana: {fruits}")
fruits.sort()
print(f"Sorted fruits: {fruits}")
fruits.reverse()
print(f"Reversed fruits: {fruits}")
# Finding the index of an element
index_of_cherry = fruits.index("cherry")
print(f"Index of cherry: {index_of_cherry}")

#Creating tuples
# Creating a tuple
my_tuple = (1, 2, 3, "apple", "banana")
print(f"My tuple: {my_tuple}")
# Accessing elements from a tuple
print(f"First element: {my_tuple[0]}")
print(f"Last element: {my_tuple[-1]}")
# Slicing a tuple
print(f"First two elements: {my_tuple[:2]}")
# Concatenating tuples
another_tuple = (4, 5, 6)
combined_tuple = my_tuple + another_tuple
print(f"Combined tuple: {combined_tuple}")
# Repeating tuples
repeated_tuple = my_tuple * 2
print(f"Repeated tuple: {repeated_tuple}")
# Tuple unpacking
a, b, c, d, e = my_tuple
print(f"Unpacked values: {a}, {b}, {c}, {d}, {e}")
# Nested tuples





