# pcost.py
#
# Exercise 1.27


# f= open('Work/Data/portfolio.csv','rt')
# h=next(f)
# total=0
# for i in f:
#     print(i)
#     x= i.split(',')
#     sh=float(x[-1])*float(x[-2])
#     total+=float(sh)

# print(total)


import sys
import report

def portfolio_cost(filename):
    '''Computes the total cost (shares*price) of a portfolio file'''
    total_cost = 0.0
    for holding in report.read_portfolio(filename):
        total_cost += holding['shares'] * holding['price']
    return total_cost

def main(argv):
    if len(argv) != 2:
        raise SystemExit(f'Usage: {argv[0]} portfolio_file')
    print(f'Total cost: {portfolio_cost(argv[1]):.2f}')

if __name__ == '__main__':
    main(sys.argv)
