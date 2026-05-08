a=[1,1,1,2,2,3,4,4]
for i in range(len(a)):
    c=0
    for j in range(len(a)):
        if a[i]==a[j]:
            c+=1
    f=0
    for k in range(i):
        if a[i]==a[k]:
            f=1
    if f==0:
        print(a[i],"->",c)