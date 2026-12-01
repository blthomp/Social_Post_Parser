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
#tallyamountorwhatever(whole)
#and whatever else we need
