#Homework plan. The overall task of this homework is to create code that works like madlibs.
#Task one: Import the mad libs data into a list
mad_lib = open('ifiwerepresident.txt')
lib = mad_lib.read()  
mad_lib.close()
print(lib)

libwords = lib.split(' ')
print(libwords)


#Task two: make a function that can append strings into the list and prints out each sentence with the missing string
def fillin(list):
    for word, index in enumerate(list):
        if word == 'person':
            insert = input("Give the name of a person in the room: ")
            list[index, index+2] = insert
            
            
        #elif word ==
#Task three: include conditionals that verify if the user input is a string
#Task four: be able to print the final edited madlib
fillin(libwords)