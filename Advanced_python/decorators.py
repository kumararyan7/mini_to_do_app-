def logger(func):
    def wrapper(*args,**kwargs):
        print ("Running",func.__name__)
        return func(*args,**kwargs)
    return wrapper

@logger
def add (a,b):
    return a+b
print (add(2,3))