# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 2
# Question Number: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

operations=0
def fibonacci(n,a=0,b=1):
    return [] if n==0 else [a]+fibonacci(n-1,b,a+b)
def factorial(n):
    return 1 if n<=1 else n*factorial(n-1)
def recursive_sum(a,i=0):
    return 0 if i==len(a) else a[i]+recursive_sum(a,i+1)
def search(a,target,lo,hi):
    if lo>hi: return -1
    mid=(lo+hi)//2
    if a[mid]==target: return mid
    return search(a,target,lo,mid-1) if target<a[mid] else search(a,target,mid+1,hi)
def pipeline(values,discount=10):
    clean=list(filter(lambda x:x>=0,values))
    evens=list(filter(lambda x:x%2==0,clean))
    print('Clean:',clean,'Even:',evens,'Squares:',list(map(lambda x:x*x,evens)),'Discounted:',list(map(lambda x:round(x*(1-discount/100),2),clean)))
def run():
    global operations
    while True:
        c=input('1 Fibonacci 2 Factorial 3 Sum 4 Search 5 Pipeline 0 Exit: ')
        if c=='0': break
        try:
            if c in ('1','2'):
                n=int(input('n (0-100): '))
                if not 0<=n<=100: raise ValueError('Out of range')
                print(fibonacci(n) if c=='1' else factorial(n))
            elif c in ('3','4','5'):
                values=list(map(int,input('Space-separated integers: ').split()))
                if len(values)>500: raise ValueError('Maximum 500 values')
                if c=='3': print(recursive_sum(values))
                elif c=='4':
                    values.sort(); print('Sorted:',values,'Index:',search(values,int(input('Target: ')),0,len(values)-1))
                else: pipeline(values,discount=15)
            else: print('Invalid choice'); continue
            operations+=1
        except ValueError as e: print('Invalid input:',e)
    print('Total operations:',operations)
run()
