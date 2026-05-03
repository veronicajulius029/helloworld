def my_function(**kids):
    for key,value in kids.items():
        print(f"{key}:{value}")

my_function(name="veromnica",age=25)
    