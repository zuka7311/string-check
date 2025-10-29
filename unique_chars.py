def all_unique(s):
    return len(s) == len(set(s))

text = "hello"
print(f"{text}: {all_unique(text)}")  

text2 = "world"
print(f"{text2}: {all_unique(text2)}")  


user_input = input("Enter a string to check: ")
if all_unique(user_input):
    print(f"'{user_input}' has all unique characters!")
else:
    print(f"'{user_input}' has repeated characters!")
