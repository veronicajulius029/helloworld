#python program to check a leap year
year=int(input("Enter the year of choice: "))
#leap year conditions 
#must be divisible by 400, divisible by 4 but not 100
if year%400==0 and year%100==0:
   print(f"{year}: is a leap year")

elif year%4==0 and year%100!=0:
   print(f"{year}: is a leap year")

else:
   print("it is not a leap year")


