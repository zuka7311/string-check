def nigga(s):
    return len(s) == len(set(s))

text1 = "abracadabra"
text2 = "python"

print(f"{text1}: {nigga(text1)}")  
print(f"{text2}: {nigga(text2)}")  

user_input = input("Enter a string to check: ")
if  nigga(user_input):
    print(f"'{user_input}' has all unique characters!")
else:
    print(f"'{user_input}' has repeated characters!")
