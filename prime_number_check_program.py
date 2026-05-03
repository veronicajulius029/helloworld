#python program to check prime number 
num=int(input("Enter a number: "))
if num==1:
    print("the number is not prime")
if num>1:
    for i in range(2,num):
        if num%1==0:
            break
    else:
        print(f"{num}: is a prime number")
else:
    print(f"{num}: is not a prime number")
      

