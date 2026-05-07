import zmq
import json
import time

context = zmq.Context()
socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:9090")


def send_request(title, data):
    print("\n" + "=" * 50)
    print(f"TEST: {title}")
    print("=" * 50)

    print("\nRequest:")
    print(json.dumps(data, indent=4))

    socket.send_json(data)

    response = socket.recv_json()

    print("\nResponse:")
    print(response)

    time.sleep(2)


# -----------------------------------
# TEST 1 - ADD PHONE USER
# -----------------------------------

add_user_request = [
    {
        "command_name": "add_phone_user",
        "parameters": {
            "username": "ali",
            "phone_number": "09121234567",
            "explanation": "manual test user"
        }
    }
]

send_request("ADD PHONE USER", add_user_request)


# -----------------------------------
# TEST 2 - EDIT PHONE USER
# -----------------------------------

edit_user_request = [
    {
        "command_name": "edit_phone_user",
        "parameters": {
            "username": "ali",
            "phone_number": "09121234567",
            "new_username": "alireza",
            "new_phone_number": "09999999999"
        }
    }
]

send_request("EDIT PHONE USER", edit_user_request)


# -----------------------------------
# TEST 3 - REMOVE PHONE USER
# -----------------------------------

remove_user_request = [
    {
        "command_name": "remove_phone_user",
        "parameters": {
            "username": "alireza"
        }
    }
]

send_request("REMOVE PHONE USER", remove_user_request)

print("\nAll manual tests executed successfully.")
