from functools import reduce

def filter_sales_by_category(sales, category):
    return list(filter(lambda s: s.category == category, sales))


def map_sales_amount(sales):
    return list(map(lambda s: s.amount, sales))


def total_sales_amount(sales):
    return reduce(lambda acc, s: acc + s.amount, sales, 0)