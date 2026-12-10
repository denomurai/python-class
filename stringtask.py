name = "  JOHn  ."
print(name.replace(".","").strip().lower())

sentence_one = "The Dog Breed is German Shepherd” " 
#"only display “Breed is German"
print(sentence_one[8:-10])
sentence_two = "Defeats for the Clinton forces, this was her moment of triumph” " 
#"only display “Clinton forces"

print(sentence_two[16:30])
text= "The lazy dog; ran so fast; it hit the wall."
tex1 = text.split(";")
print(len(tex1))

first_name="  Joh.n"  
last_name="   Do,e" # Clean up and display Full name i.e John Doe

print(first_name.lstrip().replace(".","")+" "+last_name.lstrip().replace(",",""))


# Having the string r = '["E","W","C"]' #Manipulate it to display EWC
r = '["E","W","C"]'
r=r.replace('"',"")
r=r.replace(",","")
r=r.replace("[","")
r=r.replace(']','')
print(r)
