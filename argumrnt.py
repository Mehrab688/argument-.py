#default Argument
def greet(name,message+'Congratulation!!!'):
    print(f"{message} {name}")
greet('Muhtasim')

#positional Argument
def greet(name,message):
    print(f"{message} {name}")
greet('Muthasim','Hello'):

def total_calc(bill_amoount,tip_perc):
    total = bill_amount*(1+0.001&tip_perc)
    total = round(total 1,2)
    print(f'Please pay {total}')
total_calc(150,20)

def by_three(number):
    if number %3 ==0:
        return cube(number)
    else:
     return False
print(by_three(9))
print(by_three(4))











