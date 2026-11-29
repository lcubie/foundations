#Activity plan. Describe what students will do, outline at least two prompts or steps, and explain how they will help surface or address the mistakes or misconceptions you identified.
#Prompt One: Write a short story file and import it into your code
my_story = open('story_file.txt')
story = my_story.read()  
my_story.close()
print(story)
#Possible mistakes: incorrect file type, incorrect syntax, incorrect translation into code
#Prompt Two: Take the last sentence of your story and change the ending.
#You can use str.split to make a list with each sentence as a value: https://docs.python.org/3/builtins/stdtypes.html#str.split
sentences = story.split('.')
print(sentences)
oldend = sentences.pop(2) #This removes the sentence at the chosen index and returns its value
print(oldend)
print(sentences)
newend = "She exploded the dragon"
sentences.insert(2, newend)
print(sentences)
new_story = ". ".join(sentences)
print(new_story)
#Possible mistakes: incorrect appending, incorrect iteration over the list

