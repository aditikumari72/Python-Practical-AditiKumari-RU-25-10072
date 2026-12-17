# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 1
# Question Number: 1.1
# Program: Menu-Driven Number Theory & Pattern Suite

def number(prompt, minimum=0):
    while True:
        try:
            n = int(input(prompt))
            if n >= minimum: return n
        except ValueError:
            print('Enter an integer.')
        print('Minimum:', minimum)

def factors(n):
    result = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            result.append(d); n //= d
        d += 1
    if n > 1: result.append(n)
    return result

while True:
    print('1 Prime | 2 Armstrong/Palindrome | 3 GCD/LCM | 4 Pyramid | 5 Reserved | 0 Exit')
    choice = input('Choice: ')
    if choice == '0': break
    if choice == '1':
        n = number('Number: ', 1); f = factors(n)
        print('Factors:', f, 'Prime:', len(f) == 1)
    elif choice == '2':
        n = number('Number: '); s = str(n)
        print('Armstrong:', sum(int(c)**len(s) for c in s) == n, 'Palindrome:', s == s[::-1])
    elif choice == '3':
        a = number('First: '); b = number('Second: '); x,y = a,b
        while y: x,y = y,x%y
        print('GCD:', x, 'LCM:', a*b//x if x else 0)
    elif choice == '4':
        n = number('Rows: ', 1)
        for i in range(1,n+1):
            print('  '*(n-i), end='')
            for j in range(1,i+1): print(j,end=' ')
            for j in range(i-1,0,-1): print(j,end=' ')
            print()
    elif choice == '5':
        # Reserved option required by the assignment.
        pass
    else:
        print('Invalid choice'); continue
