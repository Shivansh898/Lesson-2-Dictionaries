pw = {"User1": "123456789", "Bob": "ABC123","Yusuf": "JETlearn@123","Charlie":"987654321"}
User = input("Enter your username")
if User not in pw:
    print("Username cannot be found")
else:
    Password = input("Enter your password")
    if Password == pw[User]:
        print("Congragulations! You have successfully logged in!")
    else:
        print("Incorrect password!")