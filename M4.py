a=[1,2,3,4,5]
k=2
v=99
b=[ ]
for i in range(len(a)+1):
    if i<k:
        b+=[a[i]]
    elif i==k:
        b+=[v]
    else:
        b+=[a[i-1]]
print(b)