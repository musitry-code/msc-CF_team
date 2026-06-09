n=int(input())

k=0
for i in range(n):
    j=0
    c=list(map(int, input().split()))
    for i in range(3):
        if c[i]==1:
            j+=1
    if j>1:
        k+=1
print(k)
 
