# mortgage.py
#
# Exercise 1.7
principal = 500000.0
rate = 0.05
payment = 2684.11
extra=1000
total_paid = 0.0
month=1
extra_payment_start_month = 61
extra_payment_end_month = 108

while principal > 0:
    if(month<=extra_payment_end_month and month >= extra_payment_start_month):
        principal *= (1+rate/12) 
        if(principal<(payment + extra)):
            total_paid = total_paid + principal
            principal -= principal 
        else:
            principal -= (payment + extra)
            total_paid = total_paid + (payment + extra)
    else:
        principal *= (1+rate/12) 
        if(principal<payment):
            total_paid = total_paid + principal
            principal -= principal 
        else:
            principal -= payment
            total_paid = total_paid + payment
    month+=1
    print(month , total_paid , principal)

print('Total paid', total_paid)
print(month)