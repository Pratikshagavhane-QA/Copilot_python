# use pytest to test the function
from app import add
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(-5, -5) == -10
def test_sub():
    from app import sub
    assert sub(5, 3) == 2
    assert sub(10, 5) == 5              

# add main function to run the tests
if __name__ == "__main__":
    test_add()
    test_sub()
    print("All tests passed!")
