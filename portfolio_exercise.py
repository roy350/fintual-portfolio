'''For this exercise, I have the following assumptions:
1) The names of the companies in the “allocateds” cannot be repeated.
2) It is possible to buy and sell fractions of a stock. For example, selling 0.7 stocks.
'''

class Stock:
    def __init__(self, company_name: str) -> None:
        self.company_name = company_name
        self.price = None

    def current_price(self, price: int) -> None:
        self.price = price


class Allocated:
    def __init__(self, company_name: str, percentage: int) -> None:
        self.company_name = company_name
        self.percentage = percentage

    def __str__(self) -> str:
        return f"{self.percentage}% {self.company_name}"

    def quantity_stock(self, total_stocks: int) -> int:
        return (self.percentage * total_stocks) / 100


class Portfolio:
    def __init__(self, stocks: list[Stock], allocated: list[Allocated]) -> None:
        self.stocks = stocks
        self.allocated = allocated

    def rebalance(self) -> dict[str, dict[str, int]]:
        result = {
            "sell": {},
            "buy": {},
        }
        stocks_by_company_name = {}
        allocated_company_names = []
        # The first for loop is used to group the stock by company_name.
        for stock in self.stocks:
            if stock.company_name in stocks_by_company_name:
                stocks_by_company_name[stock.company_name] += 1
            else:
                stocks_by_company_name[stock.company_name] = 1

        # Then, iterate over the allocated stocks to identify the stocks I need to retrieve.
        for element in self.allocated:
            if element.company_name in stocks_by_company_name:
                # If my stocks exceed the allocated stocks, I need to sell the excess.
                if stocks_by_company_name[element.company_name] > element.quantity_stock(len(self.stocks)):
                    result["sell"][element.company_name] = stocks_by_company_name[element.company_name] - element.quantity_stock(len(self.stocks))
                # If my stocks are below the allocated amount, I need to buy more.
                elif stocks_by_company_name[element.company_name] < element.quantity_stock(len(self.stocks)):
                    result["buy"][element.company_name] = element.quantity_stock(len(self.stocks)) - stocks_by_company_name[element.company_name]
            # If I don't have any allocated stocks, I need to buy.
            else:
                result["buy"][element.company_name] = element.quantity_stock(len(self.stocks))
            allocated_company_names.append(element.company_name)

        for key, value in stocks_by_company_name.items():
            # If I have any stocks that are not included in the allocated stocks, I need to sell them.
            if key not in allocated_company_names:
                result["sell"][key] = value

        return result


if __name__ == "__main__":
    stock1 = Stock("apple")
    stock2 = Stock("google")
    stock3 = Stock("amazon")

    allocated_stock1 = Allocated("apple", 80)
    allocated_stock2 = Allocated("amazon", 20)

    portfolio = Portfolio([stock1, stock2, stock3], [allocated_stock1, allocated_stock2])

    print(portfolio.rebalance())
    # result = {'sell': {'amazon': 0.4, 'google': 1}, 'buy': {'apple': 1.4}}