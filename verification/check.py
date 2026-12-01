"""Recover each Smith valuation from a directly constructed reduced Laplacian."""
from itertools import combinations
from math import prod

def reduced_laplacian(r,n):
    order=r*(n-1)
    edges=set()
    for i in range(r):
        vertices=[i,(i+1)%r,*range(r+i*(n-2),r+(i+1)*(n-2))]
        edges.update(tuple(sorted(pair)) for pair in combinations(vertices,2))
    a=[[0]*order for _ in range(order)]
    for i,j in edges:
        a[i][i]+=1
        a[j][j]+=1
        a[i][j]-=1
        a[j][i]-=1
    return [row[1:] for row in a[1:]]

def determinant(matrix):
    a=[row[:] for row in matrix]
    # A reduced connected graph Laplacian is positive definite.
    prev=1
    for k in range(len(a)-1):
        tail=range(k+1,len(a))
        pivot=a[k][k]
        for i in tail:
            val=a[i][k]
            a[i][k+1:]=[(pivot*a[i][j]-val*a[k][j])//prev for j in tail]
        prev=pivot
    return a[-1][-1]

def prime_factors(n):
    d=2
    while d*d<=n:
        if n%d==0:
            yield d
            while n%d==0:n//=d
        d+=1
    if n>1:yield n

def valuation(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

def rows_divisible(a,p,depth):
    modulus=p**(depth+1)
    a=[[x%modulus for x in row] for row in a]
    remaining=[]
    for _ in range(depth+1):
        while a:
            pivot=next(((i,j) for i,row in enumerate(a) for j,x in enumerate(row) if x%p),None)
            if pivot is None:break
            i,j=pivot
            row=a.pop(i)
            inv=pow(row[j],-1,modulus)
            for idx,v in enumerate(a):
                c=v[j]*inv%modulus
                a[idx]=[(x-c*y)%modulus for l,(x,y) in enumerate(zip(v,row)) if l!=j]
        remaining.append(len(a))
        a=[[x//p for x in row] for row in a]
        modulus//=p
    return remaining

for r in range(3,13):
    for n in range(3,12):
        mat=reduced_laplacian(r,n)
        factors=[1]*r+[n]*(r*(n-2)-2)+[2*r*n]
        assert determinant(mat)==prod(factors),(r,n)
        for p in prime_factors(2*r*n):
            d=valuation(2*r*n,p)
            assert rows_divisible(mat,p,d)==[sum(valuation(x,p)>i for x in factors) for i in range(d+1)],(r,n,p)
print('90 reduced Laplacians matched in order and all prime-power Smith multiplicities.')
