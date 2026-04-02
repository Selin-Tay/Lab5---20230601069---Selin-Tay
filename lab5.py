# Question 1
x = int(input("Enter a number to calculate factorial: "))

def factorial(x):
    if x == 1:
        return 1
    else:
        return x * factorial(x-1)

print(factorial(x))

#Question 2
n = int(input("Enter a number: "))


single = lambda a,b : (a ** b) / factorial(b)

def exp_n(x,n):
    if n == 0:
        return 1
    else:
        return single(x, n) + exp_n(x, n - 1)

print(exp_n(x,n))

#Question 3
s = 0
def plusMinus(n2):
    global s
    # if n2 == 0:
    #     s += 0
    # elif x % 2 == 1:
    #     singleStep = 1 / n2
    # else:
    #     singleStep = -1 / n2
    #
    # s += singleStep + plusMinus(n2 - 1)
    if n2 != 0:
        sign = 0
        if n2%2==0:
            sign=-1
        else:
            sign = 1
        s = s + (sign * 1/n2)

        plusMinus(n2-1)


n2 = int(input("Enter a number: "))
plusMinus(5)
print(s)