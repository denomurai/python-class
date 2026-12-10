# Convert a float to an integer with an inbuilt function in Python
# temp = 56.8926 to 57
temp=56.8926
temp1=int(round(temp))
print(type(temp1),temp1)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.89 
temp = 56.8926
temp2=float(round(temp,2))
print(temp2)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.893 
temp = 56.8926
temp3 =float(round(temp,3))
print(temp3)
# Convert the float below to give the results as follows
# temp=56.8926 to 8.926 
temp=56.8926
temp4=str(temp)
temp4 =temp4[3:7]
temp4=temp4[0]+"."+temp4[1:4]

print(temp4)
# NB: Use string  slice & concatenation, but have result as float 

# convert to 1234
x=1234.4567
y=str(x)
y=y[0:4]
y=y[0]+"."+y[1:4]
print(y)
