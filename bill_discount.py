def sale(bill):
  if bill > 5000:
    discount = 30
  elif bill > 3000:
    discount = 20
  elif bill > 1000:
    discount = 10
  else:
    discount = 0
  final_price = bill - (bill * discount/100)
  print("og bill:", bill)
  print("Discount", discount)
  print("Final Price", final_price)
  print("Happy valintince Day ")
  print("Continue Shopping")
amount = float(input("Enter a number"))
sale(amount)