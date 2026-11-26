def even(numbers):
    num=[]
    for i in numbers:
        if i % 2==0:
            num.append(i)
    return num
numbers=[1,2,3,4,5,6]
result= even(numbers)
print(numbers)
print(result)