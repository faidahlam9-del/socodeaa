username = input("Enter your user name: ")
password = input("Enter your password: ")
if username == "admin" and password == "password123":
    print("Login succssful")
elif username != "admin" and password == "password123":
    print("Error: Invalid username")
elif username == "admin" and password != "password123":
    print("Error: Invalid password")
else:
    print("Error: Invalid username and password")