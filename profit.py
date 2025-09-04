productprice=int(input("enter the price of the product"))
resaleprice=int(input("enter the resale price of the product"))
if productprice<resaleprice:
    print("its a profit of ",resaleprice-productprice)
elif productprice>resaleprice:    
    print("you faced a loss of",productprice-resaleprice)
else:
    print("no profit no loss")