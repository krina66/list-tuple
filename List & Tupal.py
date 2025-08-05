#   List & Tupal.
'''
data= [1,2,3,4,5,6,7,8,9,10]
print(data)
data.append(11)
print(data)

numbers = input("enter the number of list:")
numbers = list(numbers.split())
print(" largest number:", max (numbers))
print(" smallest number:", min (numbers))

numbers= (1,2,2,3,4,4,5)
unique_numbers = set(numbers)
print("unique values from the tupal:",unique_numbers)

data=[10,20,30,40,50]
data[3] = 80
print("updated list:",data)

nested_list=[1,[2,3],4]
nested_list[1][0]=100
print("updated nested list:",nested_list)

my_list = [1,2,3]
my_list.append(4)
my_list.remove(2)
my_list[0]=10
print("update list:",my_list)

my_tuple = ([1,2],[3,4],[5,6])
my_tuple[0][1]=66
print("modified tuple:",my_tuple)

a=10
b=20
print("before swapping:")
print("a=",a)
print("b=",b)

temp=a
a=b
b=temp

print("after swapping:")
print("a=",a)
print("b=",b)

a=5
b=15
print("before swapping:")
print("a=",a)
print("b=",b)

a,b=b,a

print("after swapping:")
print("a=",a)
print("b=",b)
'''
