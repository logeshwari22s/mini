try:
    correct_pin=12345
    attempts=2

    while attempts>0:
        pin=int(input("enter pin:"))

        if pin ==correct_pin:
            print("access granted")
            break
        else:
            attempts-=1
            print("wrong pin.attempts left:",attempts)
        if attempts==0:
            raise Exception("card blocked")
        
except ValueError:
    print("invalid pin format")

except Exception as e:
    print("error:",e)
        
    
        
