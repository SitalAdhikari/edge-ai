#  *args -> values in tuple
def add (*hello):
	total = 0
	
	for number in hello:
		total= total+ number
	return total

print(add(1,2))
print(add(1,2,3,4))

# **kwargs -> values in dictonaries:
def student(**kwargs):
	print(kwargs)
	
student(name='hello', rollno= 5, city='pokhara')


# lamda function:
#def square(x):
#	return x * x

square = lambda x: x*x

print(square(5))

add = lambda a,b : a+b
print(add(5,6))


# check even or odd:
is_even = lambda x : x % 2 == 0
print(is_even(5))

#map() -> it return map object , we need to convert it to our desire datatype like list:
def cube (x):
	return x*x*x
l1 = [1,2,3]
cubed_list = list(map(cube,l1))
print(cubed_list)

#lambda with map():
l_cube =list(map( lambda x: x*x*x, [4,5,6]))
print(l_cube)

# filter:
def filter_fun(x):
	return x > 4
print(list(filter(filter_fun,[3,4,5,6,7])))
print(list(filter(lambda x: x>4,[3,4,5,6,7])))

# list comprehension:
numbers = [1,2,3,4,5]
squares = [n **2  for n in numbers]
print(squares)

even = [
	num
	for num in numbers
	if num % 2 ==0
] # new_list = [return_value loop condition]
print(even)

#even odd with list comprehension:
result = [ "Even" if x % 2 ==0 else "Odd" for x in numbers]
print(result)

