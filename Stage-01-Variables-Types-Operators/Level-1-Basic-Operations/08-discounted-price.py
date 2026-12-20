original_price = int(input("Enter original price: "))
discount= int(input("Enter the discount percentage: "))
discount_amount = original_price *(discount/100)
final_price = original_price - discount_amount
print("The discounted amount is", discount_amount, "and the final price is", final_price)