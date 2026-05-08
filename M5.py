a=[5,6,7,8,9,10]
k=int(input("Enter index k (0..5): "))
newsize=len(a)-1
b=[0]*newsize
i=0
while i  < newsize:
    if i<k:
        b[i]=a[i]
    else:
        b[i]=a[i + 1]
    i=i+1
a=b
print(a)