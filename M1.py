a=[1, 2, 4, 2, 5, 2, 6]
b=[]
i=0
while i<len(a):
    if a[i]!=2:
        j=len(b)
        b=b+[0]
        b[j]=a[i]
    i=i+1
print(b)