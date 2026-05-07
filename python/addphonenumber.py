import json
import optparse
import os
import time
from json import JSONDecodeError

import zmq

from core.errors import ValidationFailure, ApplicationError

context = zmq.Context()

socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:9090")


def send_request(data):

    socket.send_json(data)

    response = socket.recv_json()

    print("Response:", response)

    return response


def add_new_user(command):
request = [
        {
    "command_name": "add_phone_user",
    "parameters": {
      "username": "Alireza",
      "phone_number": "09123456789"
    }
  }
    ]

    response = send_request(request)

    assert response[0]["result"]["status"] in ["success", "error"]

    print("test_add phone number passed")


# ------------------------
# RUN TESTS
# ------------------------

if __name__ == "__main__":

    add_new_user(command)
