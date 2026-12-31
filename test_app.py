from app import app
 
 
# Test case 1: Valid addition
def test_add_numbers():
    response = app.test_client().get("/add?a=7&b=6")
    assert response.status_code == 200
    assert response.get_json() == {"result": 13}
    print("test_add_numbers passed")
 
 
# Test case 2: Division by zero error handling
def test_divide_by_zero():
    response = app.test_client().get("/divide?a=10&b=0")
    assert response.status_code == 400
    assert response.get_json() == {"error": "Division by zero is not allowed"}
    print("test_divide_by_zero passed")
 
 
if __name__ == "__main__":
    test_add_numbers()
    test_divide_by_zero()