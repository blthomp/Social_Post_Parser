#lalala
#the function name is a placeholder rn ok ok so i get the main message (FOR RIGHT NOW) from micah and i put that into a class, then i will get a search thing and have it sort out into like numbers letters n symbols ok it will count each one like letters goes into another class for letters etc etc for the other two then at the end we can see like how many of each thing we have im PRETTY sure thats what i have understood from the thing but i could be totally wrong

import re

class statfind:
    def __init__(self, text):
        self.text = text
    #find letters
    def findletters(self):
        patternforletters = r"[A-Za-z]+"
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

#counting part is wip, this is just for rn
