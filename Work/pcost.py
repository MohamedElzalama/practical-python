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


import csv
import sys

def portfolio_cost(filename):
    '''Computes the total cost (shares*price) of a portfolio file'''
    total_cost = 0.0
    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        headers = next(rows)
        for rowno, row in enumerate(rows, start=1):
            record = dict(zip(headers, row))
            try:
                nshares = int(record['shares'])
                price = float(record['price'])
                total_cost += nshares * price
            # This catches errors in int() and float() conversions above
            except ValueError:
                print(f'Row {rowno}: Bad row: {row}')
    return total_cost

def main(argv):
    if len(argv) != 2:
        raise SystemExit(f'Usage: {argv[0]} portfolio_file')
    print(f'Total cost: {portfolio_cost(argv[1]):.2f}')

if __name__ == '__main__':
    main(sys.argv)
