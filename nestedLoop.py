#nested loops

rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))
symbol = input("Enter symbol: ")

for i in range(rows):
    for j in range(columns):
        print(symbol,end="2")
    print()