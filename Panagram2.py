while True: 
    UserPangram = input("Enter a pangram of numbers 0-9: ")
    Pangram = {"1": 0,"2": 0, "3": 0,"4": 0, "5":0,"6": 0,"7": 0, "8": 0,"9": 0, "0":0}
    for i in UserPangram:
        if i in Pangram:
            Pangram[i] +=  1
    for j in Pangram.values():
        if j == 0:
            print("This is not a Pangram. Keep Trying!")
            break
    print("This is a pangram")