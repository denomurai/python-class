person={
    'name':'Alex',
    'id':148857,
    'Age':22,
    'City':'Kisumu'

}

print(person)
print(type(person))


#NB we use the key to display value
print(person['name'])
print(person['Age'])

#Add value to a dictionary
#NB the key should not exist
person['state']='kenya'
print(person)

#Update values in a dectionary
person['Age']=40
print(person)

person['ocupation']='Teacher'

person['name']='Leah'

print(person)

#Deeleting item we use del dictionart[key]

del person['City']
print(person)

            ### Dictionary method

# .keys() -> displays a list of all keys
print(person.keys())

# .values() -> display a list of all values
print(person.values())

# .items() -> displays a list of tuples of each property
print(person.items())

# .get(key) -> used to display a value
print(person.get('Age'))

# .clear removes everything
print(person.clear())


