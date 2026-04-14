# Title: Password Authentication
# Description: Checks password strength

import re

def check_password(password):
    if (len(password) >= 8 and
        re.search("[A-Z]", password) and
        re.search("[a-z]", password) and
        re.search("[0-9]", password) and
        re.search("[@#$%^&*]", password)):
        return "Strong Password"
    else:
        return "Weak Password"

def main():
    pwd = input("Enter password: ")
    print(check_password(pwd))

if __name__ == "__main__":
    main()