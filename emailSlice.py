email = input("Your email address: ")
index = email.index("@")
username = email[:index]
domain = email[index+1:]
print(f"Username is ' {username} ' and your domain is ' {domain} ' " )
