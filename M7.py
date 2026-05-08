s=input("Enter sentence: ")

r="  "

for i in range(len(s)):
    if s[i] == " ":
        r += "|"
    else:
        r += s[i]
s
print(r)