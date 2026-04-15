import threading
def show_number1(n1):
    if n1 % 2 == 0:
        print("even number")
def show_number2(n2):
    if n2 % 2 > 0:
         print("odd number")
    
num = int(input("enter a number:"))


t1 = threading.Thread(target=show_number1, args=(num,))
t1 = threading.Thread(target=show_number2, args=(num,))

t1.start()

t1.join()