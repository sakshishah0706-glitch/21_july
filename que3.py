
#Create a simple Login System using username and password.
username = input("Enter Username: ")
password = input("Enter Password: ")

if username == "admin" and password == "12345":
    print("Login Successful!")
else:
    print("Invalid Username or Password!")