input1 = input("Enter your name:")
input2 = input("Enter your surname:")
input3 = int(input("Enter your age:"))
input4 = int(input("Enter your Height"))
input5 = int(input("Enter your Weight"))
input6 = input("Enter your favourite subject")

my_tuple = (input1,input2,input3,input4,input5,input6)
my_list = list(my_tuple)

print(my_list)
# Output: ['apple', 'banana', 'cherry']