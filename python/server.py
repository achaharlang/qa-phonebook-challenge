from core.factory_command import call_func

import optparse
import zmq

from core.errors import ApplicationError


def tcp_server(ip, tcp_port):

    ctx = zmq.Context()
    s = ctx.socket(zmq.REP)

    s.bind(f"tcp://{ip}:{tcp_port}")

    while True:

        try:
            print("Server is ready to receive data...")

            msg = s.recv_json()

            print("Message Received...")

            out = []

            for cmd in msg:

                result = call_func(cmd)

                res = {
                    "command_name": cmd["command_name"],
                    "result": result
                }

                out.append(res)

            s.send_json(out)

            print("Result is sent to client...\n")

        except ApplicationError as err:

            print("APPLICATION ERROR:", err)

            s.send_json({
                "result": "error",
                "message": str(err)
            })

        except Exception as err:

            print("REAL ERROR:", err)

            s.send_json({
                "result": "error",
                "message": str(err)
            })


online_users = []

if __name__ == "__main__":

    parser = optparse.OptionParser()

    parser.add_option(
        "--port",
        type="int",
        dest="port",
        default=9090,
        help="port number"
    )

    parser.add_option(
        "--ip",
        type="str",
        dest="ip",
        default='127.0.0.1',
        help="ip"
    )

    (options, args) = parser.parse_args()

    port = 9090

    if options.port in range(1000, 9998):
        port = options.port

    tcp_server(options.ip, port)
