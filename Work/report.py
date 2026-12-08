# report.py
#
# Exercise 2.4

import csv
import sys

def portfolio_cost(filename):
    '''Computes the total cost (shares*price) of a portfolio file'''
    portfolio = []

    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        headers = next(rows)
        for row in rows:
            holding = (row[0], int(row[1]), float(row[2]))
            portfolio.append(holding)
    return portfolio

def read_prices(filename):
    f = open(filename, 'rt')
    rows = csv.reader(f)
    prices ={}
    for row in rows:
        if(len(row)>0):
            prices[row[0]]=row[1] 
    f.close()
    return prices

def print_header():
    print('%10s %10s %10s %10s' % ('Name', 'Shares', 'Price', 'Change'))
    print(('-'*10 + ' ')*4)

def print_report(report):
    print_header()
    for name, shares, price, change in report:
        price_text = f'${price:.2f}'
        print(f'{name:>10s} {shares:>10d} {price_text:>10s} {change:>10.2f}')
    
def make_report(portfolio, prices):
    report = []
    for name, shares, price in portfolio:
        current_price = float(prices[name])
        change = current_price - price
        report.append((name, shares, current_price, change))
    print_report(report)

def portfolio_report(portfolio_file, prices_file):
    portfolio = portfolio_cost(portfolio_file)
    prices = read_prices(prices_file)
    report = make_report(portfolio, prices)

def main(argv):
    if len(argv) != 3:
        raise SystemExit(f'Usage: {argv[0]} portfolio_file prices_file')
    portfolio_report(argv[1], argv[2])

if __name__ == '__main__':
    main(sys.argv)