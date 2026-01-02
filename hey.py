# enter your name and count no of characters in them

#name = input("Enter your name: ")
#count = len(name) #len= it counts the number of items in something(like a string, list etc)

#print("Number of characters in your name:", count)


#how many characters and spaces

a=input("Enter a sentence")

def count_spaces(a): # == means comparing value
    count_space=0
    count=0 #counts the characters including spaces( space is considered as a character)
    for i in a: #i is a pointer
        if i == " ":
            count_space= count_space + 1
        count= count + 1 
    print("Spaces is equal to", count_space, "Characters is equal to", count)
count_spaces(a) #called the function



        
            