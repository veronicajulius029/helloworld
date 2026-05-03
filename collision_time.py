# program to test for collision time 
def main():
    n=int(input().strip())
    for i in range(n):
        v_str, x_str=input.split(":")
        v=float(v_str)
        x=float(x_str)

        if v==0:
            print("SAFE")
        else:
            time_to_collision= x/v
            if time_to_collision <=1:
                print("SWERVE")
            elif time_to_collision <=5:
                print("BRAKE")
            else:
                print("SAFE")

main()

