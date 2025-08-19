try:
    num = int(input("enetr your number  :"))
    print(num)
except ValueError as ex:
    print("exception us",ex)
print("i am outside the try block")    
