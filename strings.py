first_name="Dennis"
second_name="Murai"

full_name=first_name+" "+second_name

print(type(first_name))
print(full_name)

my_name="TechCamp kenya"
#from the end index starts with -1
print(my_name[9])
print(my_name[-5])

#slicing [sartindex:endindex+1]
#extracting Tech
print(my_name[0:4])

print(my_name[9:14])

print(my_name[4:8])

print("number of characters using len function",len(my_name))

#string methods eg (lower, uper)
text="I am a Student"

print("my text:",text)
print("my text using uper method:",text.upper())
print("my text using lower method:",text.lower())
print("my text using title method:",text.title)
#strip() is used to remove leading and trailing spaces
#split(e) split a string using a specified charactor if you dont give a charactor it uses spaces to split the sentence

email="denokong@ymail.com"

mail=email.split("@")

full_name="    tecHCaMP keNYa    "
#Cleanup to Techcamp Kenta

print(full_name.title().strip())

text5="Python Programmin"
text6=text5.replace("Python", "Java")
print(text6)