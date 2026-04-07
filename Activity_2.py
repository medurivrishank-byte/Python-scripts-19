def match_word(list):
    counter=0
    lst_word=[]
    for word in list:
        if len(word)>1 and word[0]==word[-1]:
            counter+=1
            lst_word.append(word)
    print("List of words with the same first and last letter",lst_word)
    return counter
count=match_word(['level','random','racecar','wow','mom','hi','kick'])
print("The number of words having first and last character same",count)