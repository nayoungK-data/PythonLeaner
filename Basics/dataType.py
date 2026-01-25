# string
name1 = "Mike"
name2 = "Hannah"

# integer
num1 = 2
num2 = 100

# float
num3 = 44.5
num6 = 44.99
num7 = 44.1

# boolean
is_active = True
is_admin = False


print("String Examples:")
print(name1)
print(name2)

print("Integer Examples:")
print(num1)
print(num2)

print("Float Examples:")
print(num3)

print("Boolean Examples:")
print(is_active)
print(is_admin)


# type casting : converting one data type to another data type
# integer to float
num4 = float(num1)
print(num4)

# float to integer : rounds down the float value to the nearest integer
num5 = int(num3)
print(num5)

num5 = int(num6)
print(num5)

num5 = int(num7)
print(num5)




star = "*"

for i in range (5):
    print(star)

month = ["January", "February", "March", "April", "May"]

for i in month:
    print(i)


# range(start, stop, step) / stop number is not included
for i in range(0, 10, 2):
    print(i)

    
for i in range(5):
    print(i, end=" ")
print()

for i in range(5):
    print(star, end = "")
print()


for i in range(5):
    for j in range(5):
        print(star, end = "")
    print()


for i in range(5,0,-1):
    for j in range(i):
        print(star, end = "")
    print()

for i in range(1,6):
    for j in range(i):
        print(star, end = "")
    print()