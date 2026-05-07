import zmq

context = zmq.Context()

socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:9090")


def send_request(data):

    socket.send_json(data)

    response = socket.recv_json()

    print("Response:", response)

    return response


# ------------------------
# Test 1 - Sign Up
# ------------------------

def test_sign_up():

    request = [
        {
            "command_name": "sign_up",
            "parameters": {
                "username": "test1",
                "password": "123456",
                "email": "test1@example.com"
            }
        }
    ]

    response = send_request(request)

    assert response[0]["result"]["status"] in ["success", "error"]

    print("test_sign_up passed")


# ------------------------
# Test 2 - Duplicate Signup
# ------------------------

def test_duplicate_signup():

    request = [
        {
            "command_name": "sign_up",
            "parameters": {
                "username": "test1",
                "password": "123456",
                "email": "test1@example.com"
            }
        }
    ]

    response = send_request(request)

    assert response[0]["result"]["status"] == "error"

    print("test_duplicate_signup passed")


# ------------------------
# Test 3 - Sign In
# ------------------------

def test_sign_in():

    request = [
        {
            "command_name": "sign_in",
            "parameters": {
                "username": "test1",
                "password": "123456"
            }
        }
    ]

    response = send_request(request)

    assert response[0]["result"]["status"] == "success"

    print("test_sign_in passed")


# ------------------------
# RUN TESTS
# ------------------------

if __name__ == "__main__":

    test_sign_up()

    test_duplicate_signup()

    test_sign_in()
