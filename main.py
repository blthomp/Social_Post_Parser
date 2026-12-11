#put this at the start
baselist = []
atlist = {}
post = input("insert post (for example banana found footage you wont believe what just happened #ghostnana #spooky @mydad #ilovemydad @bananaloveranonymouse")
hash_flag = False
at_flag = False
whole = []
hash = "#"
at = "@"
x = 0
base = " "
ait = " "
has = " "
for char in post:
    if char == hash or hash_flag == True :
        hash_flag = True
        if char == " ":
            hash_flag = False
        else:
            has += char
    elif char == at or at_flag == True:
        at_flag = True
        if char == " ":
            at_flag = False
        else:
            ait += char
    else:
        base += char
    x += 1
whole.append(base)
whole.append(ait)
whole.append(has)
print(whole)

#non micah function
#sort(whole)

#non micah function
#seperate(whole)

#non micah function
#send@(whole)

#non micah function
word_count
#and whatever else we need
#put this at the end
baselist.append(base)
atlist.update({ait: [baselist]})

#for testing
print(atlist)

"""
i don thave a name for function yet Ok? Ok Ok Yay ok -------------  Ok scrap that function name is word_count
basically i recieve the words in a dictionary from destiny but i need to know what information do the keys hold and 
what information do the values hold so I can do a count for how many words there are

"""
