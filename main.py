print("Calvin")
print("Destiny")
print("Grace")
print("Mia")
print("Karson")
print("Austin")

# Social post parser

flagged_words = ["blud", "sigma", "67", "heck"]

unparsed_message = input("Message: ")
#unparsed_message = "Ayo sus blud sigma @ohio #67"

# Message moderation
# - Only moderates individual words; adding words with spaces will not work
def message_is_moderated(text_to_moderate):
    words_in_message = text_to_moderate.split(" ") # gives us a list of each word
    for current_word in words_in_message: # loops through each item in words_in_message (list)
        for current_flagged_word in flagged_words: # loops through each item in flagged_words (list)
            if current_flagged_word == current_word.lower(): # compare the current flagged word, to the current word we're checking
                #print("FLAGGED WORD DETECTED!:", current_word)
                return True # is moderated? is true
    return False # is moderated? no

print(message_is_moderated(unparsed_message))
