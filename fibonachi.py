def fibbonacci(num):
    a,b=0,1
    n=1
    while num>=n:
        print(a,end=" ")
        a,b=b,a+b
        n=n+1
fibbonacci(10)
  