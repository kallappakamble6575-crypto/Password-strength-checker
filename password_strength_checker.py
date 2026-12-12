# 8 digit password
# special character 1 , number 1,capital an small 

print("===== Password Strength Checker =====")
print("Password must contain:")
print("- At least 8 characters")
print("- At least 1 number")
print("- At least 1 special character")
print("- At least 1 uppercase letter")
user = input("Enter a password:")




print("\n--------Determining password strength---------")
special_char = "!@#$%^&*()-_+=<>?/"
if(len(user)< 8):
    print("\nWeak password:Must have atleast 8 characters")
else:
    digit = any(char.isdigit() for char in user)
    spec_char = any(char in special_char for char in user)
    upper = any(char.isupper() for char in user)

    if(digit and spec_char and upper):
        print("\nStrong Password")
    else:
        print("\nMedium Password")

        if not digit:
            print("\nShould contain atleast 1 number")
        if not spec_char:
            print("\nShould contain atleat 1 special character")
        if not upper:
            print("\nShould contain atleast 1 Uppercase letter")

