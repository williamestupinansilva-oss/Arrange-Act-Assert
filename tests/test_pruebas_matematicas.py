from app.operations import multiply


def test_multiply_two_numbers():
    result = multiply(4, 5)
    
    assert result == 20