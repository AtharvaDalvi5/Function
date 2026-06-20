def Add(a,b):
    result = a + b
    print(result)

Add(10,11)  # This will print 21

def Add(a,b):
    result = a + b
    return result

result = Add(10,11)
print(result)  # This will print 21