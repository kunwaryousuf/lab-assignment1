a=[10, 20, 30, 40, 50]
b=a[0]
i=0
while i<len(a)-1:
    a[i]=a[i + 1]
    i=i+1
a[len(a)-1]=b
print(a)