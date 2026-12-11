
amount = int(input("Enter withdrawal amount: "))

notes_500 = amount // 500
remaining = amount % 500

notes_200 = remaining // 200
remaining = remaining % 200

notes_100 = remaining // 100
remaining = remaining % 100

notes_50 = remaining // 50
remaining = remaining % 50

notes_20 = remaining // 20
remaining = remaining % 20

print("500 notes:", notes_500)
print("200 notes:", notes_200)
print("100 notes:", notes_100)
print("50 notes:", notes_50)
print("20 notes:", notes_20)
print("Remaining amount:", remaining)
