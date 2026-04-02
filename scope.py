hi =  "hello"

def greet():
    global hi
    print(hi)
    hi = "arf"
    print(hi)
greet()
print(hi)