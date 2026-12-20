original_price = int(input("Enter original price: "))
tax= int(input("Enter the tax percentage: "))
tax_amount = original_price *(tax/100)
final_price = original_price + tax_amount
print("The tax amount is", tax_amount, "and the final price is", final_price)