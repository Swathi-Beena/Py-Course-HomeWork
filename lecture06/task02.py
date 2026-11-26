def convert(gallons):
    return gallons * 3.785 #1 american gallons = 3.785L
gallons=float(input("enter gallons:"))
while gallons >=0:
    print(convert(gallons))
    gallons=float(input("enter gallons:"))

