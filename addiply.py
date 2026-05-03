# read the number of test cases
t = int(input())
for _ in range(t):
    # read the two integers
    a,b =map(int,input().split())

    #compute sum and product
    add_result=a + b
    multiply_result = a*b

    #print result
    print(add_result, multiply_result)