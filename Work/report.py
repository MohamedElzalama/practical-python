# report.py
#
# Exercise 2.4

import sys
import fileparse
from stock import Stock
from portfolio import Portfolio

def read_portfolio(filename):
    '''Reads a portfolio file into a Portfolio of Stock instances'''
    with open(filename) as f:
        portdicts = fileparse.parse_csv(f, select=['name', 'shares', 'price'], types=[str, int, float])
    holdings = [Stock(d['name'], d['shares'], d['price']) for d in portdicts]
    return Portfolio(holdings)

def read_prices(filename):
    '''Reads a prices file into a dict of name -> price'''
    with open(filename) as f:
        return dict(fileparse.parse_csv(f, types=[str, float], has_headers=False))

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
    for holding in portfolio:
        current_price = prices[holding.name]
        change = current_price - holding.price
        report.append((holding.name, holding.shares, current_price, change))
    print_report(report)

def portfolio_report(portfolio_file, prices_file):
    portfolio = read_portfolio(portfolio_file)
    prices = read_prices(prices_file)
    report = make_report(portfolio, prices)

def main(argv):
    if len(argv) != 3:
        raise SystemExit(f'Usage: {argv[0]} portfolio_file prices_file')
    portfolio_report(argv[1], argv[2])

if __name__ == '__main__':
    main(sys.argv)