a=[3,3,2,3,1,2,4,4]
u=[ ]

for x in a:
    c=0
    for y in u:
        if x==y:
            c=1
    if c==0:
        u+=[x]

print(u)