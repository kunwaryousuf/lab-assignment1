a=[8,3,5,2,9,1]
for i in range(len(a)):
    m=i
    for j in range(i+1,len(a)):
        if a[j]<a[m]:
            m=j
    t=a[i]
    a[i]=a[m]
    a[m]=t
print(a)