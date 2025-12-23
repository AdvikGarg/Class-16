def cube(num):
    return num*num*num

def by_3(number):
    if number%3 ==0:
        return cube(number)
    
    else:
        return False
    
num=int(input('Enter a number: '))
print(by_3(num))       