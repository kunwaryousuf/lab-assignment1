line=input("Enter a line: ")
word=" "
longest=" "
for ch in line + " ":
    if ch!=" ":
        word+=ch
    else:
        if len(word)>len(longest):
            longest=word
        word=" "
print("Longest:", longest)
print("Length:", len(longest))