'''
#Write a program that takes a string as input and prints its length
s1=input('write a string :  ')
print(len(s1))

#Convert the string "hello world" to uppercase.
s1=('hello world')
print(s1.upper())

#Convert the string "JAVASCRIPT IS FUN" to lowercase.
s1=('JAVASCRIPT IS FUN')
print(s1.lower())

#Convert the string "tHis iS a MiXeD cAsE sTrInG" to lower case.
s1=('this is a MiXed cAsE sTrInG')
print(s1.lower())

#Combine the strings "Hello" and "World" with a space in between to form "Hello World".
s1=('Hello')
s2=('World')
#s3=s1+' '+s2
s3=f'{s1} {s2}'
print(s3)

#Given two strings, str1 = "javascript" and str2 = "3.9", create the string "javascript 3.9".
str1='javascript'
str2='3.9'
s3=f'{str1} {str2}'
print(s3)

#Given the string "javascript", print the character at index 0.
s1='javascript'
print(s1[0])

#Given the string "Programming", print the last character.
s1='Programming'
print(s1[-1])
print(input('enter the word :')[-1])

#Given the string "abcdefg", extract the substring "cde".
s1=('abcdefg')
print(s1[2:5:1])
print(input('enter the word:')[2:5:1])

#Given the string "1234567890", extract the first five characters.
s1=('1234567890')
print(s1[0:5:1])

#Given the string "qwertyuiop", extract the last three characters.
s1=('qwertyuiop')
print(s1[-1:-4:-1])
reversed_s1=s1[::-1] #Using slicing and reversed function
print(reversed_s1)
reversed_s1=''.join(reversed(s1)) #using reversed and join function
print(reversed_s1)

#Reverse the string "hello".
s1=('hello')
reversed__s1=s1[::-1]
print(reversed__s1)
reversed_s1=''.join(reversed(s1))
print(reversed_s1)

#Check if the substring "world" exists in the string "hello world".
s1="hello world"
print("world" in s1)

#Find the starting index of the first occurrence of the substring "is" in the string "This is a test string. This is another one.".
s1='This is  a test string. This is another one.'
index=s1.find('is')
print(index)

#Find the starting index of the last occurrence of the substring "is" in the same string.
s1='This is  a test string. This is another one.'
index=s1.rfind('is')
print(index)

#Count the number of times the letter 'a' appears in the string "banana".
s1='banana'
print(s1.count('a'))

#Count the number of times the substring "the" appears in the string "The quick brown fox jumps over the lazy dog. The dog barks loudly.". (Consider case-insensitivity if you want an extra challenge).
s1="The quick brown fox jumps over the lazy dog. The dog barks loudly."
n=s1.count('the')
print(n)
n=s1.lower() .count('the')
print(n)

#Check if the string "filename.txt" ends with ".txt".
s1='filename.txt'
print(s1.endswith('txt'))

#Check if the string "javascript code" starts with "jav".
s1='javascript code'
print(s1.startswith('jav'))
'''




''''
#Write a program that takes a list as input and prints its length.  
s1=input('enter the list: ')
print(len(s1))

#Given the list [10, 20, 30, 40, 50], print the first and last elements.  
n=[10,20,30,40,50]
print(n[0:6:4])

#Check if the value 3.9 exists in the list ["javascript", "python", "3.9", "c++"].
n=["javascript","python","3.9","c++"]
print("3.9" in n)

# Append the string "World" to a list containing ["Hello"].  
n=["Hello"]
n.append("World")
print(n)

#Given a list of strings ["apple", "BANANA", "ChErRy"], convert every element to lowercase.  
n=['apple','BANANA','chErRy']
lower_n=[s.lower() for s in n] 
print(lower_n)

#Reverse the order of elements in the list [1, 2, 3, 4, 5].  
n=[1,2,3,4,5]
n.reverse()
print(n)

#Combine two lists, list1 = [1, 2] and list2 = [3, 4], into a single list [1, 2, 3, 4]. 
n1=[1,2]
n2=[3,4]
n3=n1+n2
print(n3)

#Given the list ["a", "b", "c", "d", "e", "f", "g"], extract a sub-list containing ["c", "d", "e"].
n=["a","b","c","d","e","f","g"]
print(n[2:5:1])

#From the list [1, 2, 3, 4, 5, 6, 7, 8, 9, 0], extract the first five elements. 
n=[1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(n[0:5:1])

#Extract the last three elements from the list [10, 20, 30, 40, 50].
n=[10, 20, 30, 40, 50]
print(n[-1:-4:-1])

#Find the index of the first occurrence of 10 in the list [5, 10, 15, 10, 20].
n=[5, 10, 15, 10, 20]
pop=n.index(10)
print(pop)

#Find the index of the last occurrence of 10 in the same list.  
n=[5, 10, 15, 10, 20]
last_index=len(n) - 1 - n[::-1].index(10)
print(last_index)

#Count how many times the number 5 appears in the list [5, 1, 5, 2, 5, 3].  
n=[5,1,5,2,5,3]
print(n.count(5))
print(n)

#Count the number of strings in a list that start with "jav" (e.g., ["javascript", "java", "python"])
s1=["javascript", "java", "python"]
count=sum(1 for s in s1 if s.startswith("jav"))
print(count)

#Given a list of filenames, create a new list containing only those that end with ".txt".
filenames = ["document.txt", "image.png", "notes.txt", "script.py", "data.txt"]
txt_files = [f for f in filenames if f.endswith(".txt")]
print(txt_files)

filename=["file.txt","ram.txt","ajay.txt","book","phone.txt","ram"]
n=[s for s in filename if s.endswith(".txt") ]
print(n)

#Count how many times "The" appears in a list of words, regardless of whether it is "the", "THE", or "The"
n=["The", "quick", "brown", "the", "dog", "ran", "THE", "away"]
if n.lower()
n.count('the')
print(s)

#words = ["The", "quick", "brown", "the", "dog", "ran", "THE", "away"]
#count = 0
#for w in words:
 #   if w.lower() == "the":
  #      count += 1
#print(count)  


#x=('Apple','Banana','Orange')
#y=list(x)
#y[1]='kiwi'
#x=tuple(y)
#print(x)
'''




'''
#Create a dictionary representing a car with keys "brand", "model", and "year". Print the "model" value. 
car={'brand':'bmw ','model':' m15','year':'2026 '}
print(car['model'])

#Change the "year" of the car dictionary from 2020 to 2024.  
car={'brand':'bmw','model':' m15','year':'2020 '}
car['year']=2024
print(car)

#Add a new key-value pair "color": "blue" to an existing dictionary.  
car={'brand':'bmw','model':' m15','year':'2020 '}
car['color']='blue'
print(car)

#Remove the key "model" from a dictionary using the pop() method. 
car={'brand':'bmw','model':' m15','year':'2020 '}
car.pop('model')
print(car)

#Check if the key "name" exists in the dictionary {"name": "Alice", "age": 25}.
s={'name':'Alice','age':25}
print('name' in s)

#Print all the keys of a dictionary.  
car={'brand':'bmw','model':' m15','year':'2020 '}
print(car.keys())

#Print all the values of a dictionary.  
car={'brand':'bmw','model':' m15','year':'2020 '}
print(car.values())
'''

'''
s1={1,2,2,3,4,4,5}
print(s1)
#or
s1=[1,2,2,3,3,4,4,5]
num=list(set(s1))
print(num)

#Given the set {"apple", "banana", "cherry"}, add the element "orange" to it.  
fruits={'apple','banana','cherry'}
fruits.add('orange')
print(fruits)

#Given the set {"red", "green", "blue"}, remove "green" from the set.  
colour={'red','green','blue'}
colour.discard('green')
print(colour)

#Check if the element "yellow" exists in the set {"red", "blue", "yellow", "white"}.  
colour={'red','blue','yellow','white'}
print('yellow'in colour)

#Given two sets, set1 = {1, 2, 3} and set2 = {3, 4, 5}, find their union (all unique elements from both)
s1={1,2,3}
s2={3,4,5}
unique_elements=s1|s2
print(unique_elements)

#Given set1 = {1, 2, 3} and set2 = {3, 4, 5}, find their intersection (elements present in both).  
s1={1,2,3}
s2={3,4,5}
unique_elements=s1&s2
print(unique_elements)

#Given set1 = {1, 2, 3} and set2 = {3, 4, 5}, find the difference (elements in set1 but not in set2).  
s1={1,2,3}
s2={3,4,5}
difference=s1-s2
print(difference)
#Check if {1, 2} is a subset of {1, 2, 3, 4}.  
s1={1,2,3,4}
s2={1,2}
s3=s2.issubset(s1)
print(s3)

#Clear all elements from the set {"a", "b", "c"} so that it becomes an empty set.
s1={'a','b','c'}
print(s1.clear())
'''