# Slicing is create a substring by extracting elements from another string
#By Slice() or indexing[]
#In Indexing we have [start:stop:step]

name= "Bro Code"
first_name = name[0:3]
last_name = name[4:8]
last_name_2 = name[4:]
alert_name = name[0:8:3]
reversed_name = name[::-1]
print(first_name)
print(last_name)
print(last_name_2)
print(alert_name,'alert')
print('String reverse', reversed_name)

#slice function

website1 = "http://www.google.com"
website2 = "http://wikipedia.com"
slice = slice(7, -4)

print(website1[slice])
print(website2[slice])