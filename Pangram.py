while True: 
    UserPangram = input("Enter a pangram of numbers 0-9: ")
    Pangram = ["0","1","2","3","4","5","6","7","8","9"]
    Pan = []
    for i in UserPangram:
        if i in Pangram and i not in Pan:
            Pan.append(i)
    if len(Pan) == 10:
        print("You have won the Pangram! Well Done!")
    elif len(Pan) < 10 and len(Pan) >= 5:
        print("Almost there! Just about!!")
    else:
        print("Keep trying!")
    print(Pan)


