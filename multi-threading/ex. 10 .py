import threading
def show_name():
    print(threading.current_thread().name)
def show_numbers():
    print(threading.current_thread().numbers)

t1 = threading.Thread(target=show_name)
t2 = threading.Thread(target=show_numbers)

t1.start()
t1.join()

t2.start()
t2.join()