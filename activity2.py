amount=int(input("enter the amount for withdraw: "))
note_100=amount//100
note_50=(amount%100)//50
note_10=((amount%100)%50)//10
print(f"notes of 100 rupee: {note_100}")
print(f"notes of 50 rupee: {note_50}")
print(f"notes of 10 rupee: {note_10}")