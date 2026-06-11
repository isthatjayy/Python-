mydic  = {}
count = int(input("Enter the number of key:"))
for i in range(0, count):
    key = input("Enter key:")
    value = input("Enter value:")
    mydic[key] = value

    for i in mydic:
        print(f"key is {i} and value is {mydic[i]}")