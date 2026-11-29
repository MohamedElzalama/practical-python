# pcost.py
#
# Exercise 1.27
f= open('Work/Data/portfolio.csv','rt')
h=next(f)
total=0
for i in f:
    print(i)
    x= i.split(',')
    sh=float(x[-1])*float(x[-2])
    total+=float(sh)

print(total)