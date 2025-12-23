def amount(bill,tip):
    total=bill+(tip/100*bill)
    print('The total billing amount is: ',total)

b=float(input('Enter the bill: '))
t=float(input('Enter the tip percentage: '))

amount(b,t)    
    
    