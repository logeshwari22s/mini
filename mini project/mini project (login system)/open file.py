try:
    filename=input("enter the name:")
    data=input("enter text:")

    if filename=="anisha":
        raise Exception("file name cannot empty")
    f=open(filename,"w")
    f.write(data)

    print("data written successfully")

except Exception as e:
    print("error:",e)

finally:
    try:
        f.close()
        print("file closed")
    except:
        print("file not created")

