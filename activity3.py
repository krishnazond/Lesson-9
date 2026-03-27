print("enter 1 for bike and 2 for car")
choice=int(input("enter your choice"))

if choice==1:
    print("either choose scooty which is 1 or scooter which is 2")
    choice2=int(input("enter your choice"))
    if choice2==1:
        print("you have selected scooty")

    else:
        print("you have selected a scooter")

elif choice==2:
    print("you can choose a sedan which is 1 or a XUV which is 2")
    choice3=int(input("enter your choice"))
    if choice3==1:
        print("you have selected sedan")
    else:
        print("you have selected  XUV")

else:
    print("Wrong choice!")        

            