
from datetime import datetime

def show_time(func):
    def wrapper():
        print("Поточний час:", datetime.now())
        func()
    return wrapper
