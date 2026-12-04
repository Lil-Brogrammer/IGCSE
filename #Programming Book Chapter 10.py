'''
# Practice task 1
task = [None] * 3
index = int(input("Enter the index of the task (0-2): "))
data_item = input("Enter the task data: ")

task[index] = data_item

index = int(input("Enter the index of the task to retrieve (0-2): "))
print(task[index])
'''

'''
# 2d array example
chessboard = [[None for i in range(8)] for j in range(8)]

chessboard[0][0] = 'wC'
chessboard[3][0] = 'wQ'

for row_counter in range(0, 8):
  for col_counter in range(0, 8):
     if chessboard[col_counter][row_counter] == 'wQ':
        print('(' + str(col_counter) + ',' + str(row_counter) + ')')
'''

'''
# EoC Task 1b
Numbers = [None] * 1000
index = int(input("Enter the index of the task (0-999): "))
data_item = input("Enter the number to store: ")

Numbers[index] = data_item

index = int(input("Enter the index of the task to retrieve (0-2): "))
print(Numbers[index])
'''

# # EoC Task 2a
# from turtle import *

# pensize(50)
# line_length = 20
# colours = ['Red', 'Orange', 'Yellow', 'Blue', 'Green', 'Indigo', 'Violet']

# for i in range(0, len(colours)):
#     pencolor(colours[i])
#     forward(line_length*(i+1))
#     right(72)

# mainloop()

# EoC Task 2b
# from turtle import *

# pensize(50)
# line_length = 20
# colours = ['Red', 'Orange', 'Yellow', 'Blue', 'Green', 'Indigo', 'Violet']

# for i in range(0, len(colours)):
#     length = line_length*(i+1)
#     pencolor(colours[i])
#     forward(length)
#     right(72)

# for j in range(0, len(colours)):
#     length = length + 15
#     pencolor(colours[j])
#     forward(length)
#     right(72)

# mainloop()

# EoC Task 2c

# from turtle import *
# import random

# pensize(50)
# line_length = 20
# colours = ['Red', 'Orange', 'Yellow', 'Blue', 'Green', 'Indigo', 'Violet']

# for i in range(0, len(colours)):
#     length = line_length*(i+1)
#     pencolor(random.choice(colours))
#     forward(length)
#     right(72)

# for j in range(0, 3):
#     length = length + 15
#     pencolor(random.choice(colours))
#     forward(length)
#     right(72)

# mainloop()

# EoC Task 4b

# num1 = int(input("Enter the first digit: "))
# num2 = int(input("Enter the second digit: "))
# num3 = int(input("Enter the third digit: "))
# num4 = int(input("Enter the fourth digit: "))
# num5 = int(input("Enter the fifth digit: "))
# num6 = int(input("Enter the sixth digit: "))
# numbers = [num1, num2, num3, num4, num5, num6]

# for i in range(0, 5):
#     if numbers[i] == numbers[(len(numbers)-1)-i]:
#         palindrome = True
#     else:
#         palindrome = False

# if palindrome == True:
#     print("palindrome!")
# else:
#     print("Not a palindrome!")


# Chapter 11 preview/key concepts

# myFile = open("sample.txt", 'w')
# myFile.write("hmm whaa")
# myFile.close()

# myFile = open("sample.txt", 'r')
# myList = myFile.read().split()
# print(myList[1])
