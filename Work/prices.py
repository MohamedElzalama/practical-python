# Exercise 2.6
import csv

def read_prices(filename):
    f = open(filename, 'rt')
    rows = csv.reader(f)
    headers = next(rows)
    prices ={}
    for row in rows:
        if(len(row)>0):
            prices[row[0]]=row[1] 
    f.close()
    return prices


print(read_prices('Work/Data/prices.csv'))