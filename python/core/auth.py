import bcrypt
import peewee

from peewee import IntegrityError

from core.models import before_request, Users, teardown_request


def sign_up(command):

    before_request()

    try:

        password = command["password"]
        email = command["email"]
        username = command["username"]

        salt = bcrypt.gensalt(rounds=5)

        hashed_pw = bcrypt.hashpw(
            password.encode('utf-8'),
            salt
        )

        Users.create(
            username=username,
            email=email,
            password=hashed_pw.decode('utf-8'),
            salt=salt.decode('utf-8')
        )

        return {
            "status": "success",
            "message": f"user {username} added successfully"
        }

    except IntegrityError:

        return {
            "status": "error",
            "message": "username already exists"
        }

    finally:

        teardown_request()


def sign_in(command):

    from server import online_users

    before_request()

    try:

        username = command["username"]
        password = command["password"]

        user = Users.get(Users.username == username)

        if bcrypt.hashpw(
            password.encode('utf-8'),
            user.salt.encode('utf-8')
        ) == user.password.encode('utf-8'):

            online_users.append(username)

            return {
                "status": "success",
                "message": f"user {username} signed in successfully"
            }

        return {
            "status": "error",
            "message": "wrong password"
        }

    except peewee.DoesNotExist:

        return {
            "status": "error",
            "message": f"user {username} does not exist"
        }

    finally:

        teardown_request()


def logout(command):

    from server import online_users

    username = command["username"]

    if username in online_users:
        online_users.remove(username)

    return {
        "status": "success",
        "message": f"user {username} signed out successfully"
    }
