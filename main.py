#put this at the start
baselist = []
atlist = {}

#put this at the end
baselist.append(base)
atlist.update({ait: [baselist]})

#for testing
print(atlist)
#lalala
#the function name is a placeholder rn ok ok so i get the main message (FOR RIGHT NOW) from micah and i put that into a class, then i will get a search thing and have it sort out into like numbers letters n symbols ok it will count each one like letters goes into another class for letters etc etc for the other two then at the end we can see like how many of each thing we have im PRETTY sure thats what i have understood from the thing but i could be totally wrong

import re

class statfind:
    def __init__(self, text):
        self.text = text
    #find letters
    def findletters(self):
        patternforletters = r"[A-Za-z]"
        letters = re.findall(patternforletters, self.text)
        return letters
    
    #find numbers
    def findnumbers(self):
        numbers = re.findall(r"\d+", self.text)
        return numbers
    
    #find symbols
    def findsymbols(self):
        patternforsymbols = r"[^A-Za-z0-9]"
        symbols = re.findall(patternforsymbols, self.text)
        return symbols
        
main_message = statfind("the message here i lowkey forgot it lmao </3 67")

print(main_message.findletters())
print(main_message.findnumbers())
print(main_message.findsymbols())
#micah will give me the whole post and I will sort it into main message hashtag and @. I will put the three of them into lists. Written by Jacob V.
def sort_algo():
    words=[]
    wordsyouneedtosort=input("What word do you want? ")#input what I sort
    words.append(wordsyouneedtosort)
    words.sort()
    return(words)

#Micah is calling my function, sort_hash. Micah is providing the hashtags of the post as a parameter. I will then sort them into a list and create a function count the amount of times that same hashtag is repeated, and return it as an integer value
def sort_hash(tag):
  hashtag_input.append(tag)
  hashtag_input.sort
def search_hash(lis, product, num=0): #only input TWO variables!!!!!!!
    #variable 1 is the name of the list
    #variable 2 is what you're searching for in the list
    for hash in lis:
        if product == hash:
          num=num+1
    return(product + " is found " + str(num) + " times!")
    num=0
#Micah is calling my function, sort_#. Micah is providing the hashtags of the post as a parameter. I will then sort them into a dictionary and count the amount of times that same hashtag is repeated, and put it as the value.

#helpmehelpmehelopehlpe help m HELP
#i don thave a name for function yet Ok? Ok Ok Yay ok -------------  Ok scrap that function name is word_count basically i recieve the words in a dictionary from destiny but i need to know what information do the keys hold and what information do the values hold so I can do a count for how many words there are

#counting part is wip, this is just for rn
