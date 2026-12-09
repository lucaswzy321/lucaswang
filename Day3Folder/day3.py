# Write all your codes for Day 3 here.
# COMMENT out the previous task before going on to the next task
# print("hello from day3")

# ########################################################################
# # Task 1:
# name = input("What is your name? ")
# print(name)
# title = input("What is your title? ")
# print(title)
# command = input("What is your command? ")
# print(command)
# print (title  + name + " commands the peasants to " + command + "!")

# ########################################################################
# # Task 2:
# var1 = 1000
# print(str(var1))
# var2 = 2000
# var3 = int(var1 + var2)
# print(str(var3))

# name = "peter" #string var
# num_pens = 200 #integer
# print (name + " bought " + str(num_pens) + " pens.")


# ########################################################################
# # Task 3:
# num1 = input("num1: ")
# num2 = input("num2: ")
# print(int(num1) + int(num2))


# ########################################################################
# # Task 4:
# num_apples = input("how many apples u wanna buy tell me now")
# print(num_apples)
# num_1 = input("how much is one apple?")
# print(num_1)

# print("$" + str(int(num_1)*int(num_apples)))

# ########################################################################
# # Task 5:
# age1 = input("bro how old are you")
# print(age1)
# age2 = input("sis how old are you")
# print(age2)

# if int(age1) >int(age2):
#     print("eh so bro u older than ur sis ah")
# else:
#     print("eh so sis u older than ur bro ah")
########################################################################
# Task 6:
real_password = "die_at_once_LOL"

user_input = input("what is the password?")

if real_password == user_input:
    print("too bad! access..................gran...granted")
else:
    print("congradulations access denied!")
########################################################################
# Task 7:
import random
for counter in range (1,100):
    print(random.randint(1,1000))

########################################################################
# Task 8:
import random
num_1=random.randint(2003,274839)
num_2=random.randint(2003,274839)


user_input = input(str(num_1) + "+" + str(num_2))

if int(user_input) == sum:
    print("tell me what is 86879468766863355438754865454867*78779998654555785")
else: print("you are expelled dont let me see ur face ever again")

########################################################################
# Additional exercises: