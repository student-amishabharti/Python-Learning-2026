# password_len = int(input("Enter password:",))

# if password_len < 6:
#     strength = "Weak"
# elif password_len <= 10:
#     strength = "Medium"
# else:
#     strength = "Strong"

# print("password is:", strength)





password = "Secure3p@ass"
password_length = len(password)

if len(password) < 6:
    strength = "Weak"
elif len(password) <=10:
    strength = "Medium"
else:
    strength = "Strong"
print("Password strength is:", strength)            