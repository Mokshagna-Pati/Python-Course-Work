amount = int(input())
pen = 2
pencil = 4
total_pens = amount // pen
print("total pens can be bought = ",total_pens)
remaining_amount = amount % pen
print("after purchase remaining amount = ",remaining_amount)
total_pencils = remaining_amount // pencil
print("total pencil can be bought with remaining amount = ", total_pencils)
remining_balance = remaining_amount % pencil
remaining_balance = remaining_amount % pencil
print("remaining balance",remaining_balance)
