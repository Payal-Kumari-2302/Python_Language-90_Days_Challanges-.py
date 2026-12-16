#Format specifiers={Value: flags} format a calue based on what flags are inserted


price1 = 3.14159
price2 = -987.65
price3 = 12.34

price1(f"Price 1 is ${price1:.2f}")
price1(f"Price 2 is ${price1:.2f}")
price1(f"Price 3 is ${price1:.2f}")

price1(f"Price 1 is ${price1:.1f}")
price1(f"Price 2 is ${price1:.1f}")
price1(f"Price 3 is ${price1:.1f}")


price1(f"Price 1 is ${price1:10}")
price1(f"Price 2 is ${price1:10}")
price1(f"Price 3 is ${price1:10}")


price1(f"Price 1 is ${price1:<10}")
price1(f"Price 2 is ${price1:<10}")
price1(f"Price 3 is ${price1:<10}")

price1(f"Price 1 is ${price1:>10}")
price1(f"Price 2 is ${price1:>10}")
price1(f"Price 3 is ${price1:>10}")

price1(f"Price 1 is ${price1:^10}")
price1(f"Price 2 is ${price1:^10}")
price1(f"Price 3 is ${price1:^10}")

price1(f"Price 1 is ${price1:+}")
price1(f"Price 2 is ${price1:+}")
price1(f"Price 3 is ${price1:+}")

price1(f"Price 1 is ${price1: }")
price1(f"Price 2 is ${price1: }")
price1(f"Price 3 is ${price1: }")


price1 = 3000.14159
price2 = -9870.65
price3 = 1200.34


price1(f"Price 1 is ${price1:, }")
price1(f"Price 2 is ${price1:, }")
price1(f"Price 3 is ${price1:, }")


price1(f"Price 1 is ${price1:+,.2f}")
price1(f"Price 2 is ${price1:+,.2f}")
price1(f"Price 3 is ${price1:+,.2f}")
