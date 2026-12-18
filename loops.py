fruits=['Apple','Banana','Lemon','mango']

for x in fruits:
    print(x)

for i in fruits:
    print("Hello!")
i=0
num=[1,2,3,4,5]
for i in num:
    print("Dennis")
print("\n\n")
num1=list(range(1,101))

for nums in num1:
    print(nums)

#printing even numbers from 1-50
print("\nprinting even numbers from 1-50\n")
my_list=list(range(1,51))
val1=[]
for i in my_list:
    if i%2==0:
        # print(i)
        val1.append(i)
print(val1)

#display numbers divisible by 5  between 100 and 200 using loops.
num2=list(range(100,201))
val2=[]
for i in num2:
    if i%5==0:
        val2.append(i)
print(val2)
##display numbers divisible by 5 and 7 between 1 and 200 using loops
print("\nnumbers divisible by 5 and 7 between 1 and 200\n ")
num3=list(range(1,201))
val3=[]
for i in num3:
    if i%5==0 and i %7==0:
        # print(i)
        val3.append(i)
print(val3)


