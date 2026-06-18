# add function here
def add(a, b):
    return a + b

# sub function here
def sub(a, b):
    return a - b    
# add main function to run
if __name__ == "__main__":
    # run the add function with sample inputs
    result = add(2, 3)
    print(f"add(2, 3) = {result}")
    # run the sub function with sample inputs
    result = sub(5, 3)
    print(f"sub(5, 3) = {result}")  
    result = add(-1, 1)
    print(f"add(-1, 1) = {result}")
    result = add(0, 0)
    print(f"add(0, 0) = {result}")
    result = add(-5, -5)
    print(f"add(-5, -5) = {result}")        
    result = sub(10, 5)
    print(f"sub(10, 5) = {result}")  
