while True:
    VowelList = {"a": 0,"e": 0, "i": 0,"o": 0, "u":0}
    UserWord = input("Enter a word: ")
    for i in UserWord:
        if i in VowelList:
            VowelList[i] +=  1
    print(VowelList)

