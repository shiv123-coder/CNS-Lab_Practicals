import socket
import os

SERVER_IP = '127.0.0.1'
PORT = 65432

def run_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((SERVER_IP, PORT))
            print("Connected to server.")

            data = s.recv(1024)
            print(f"Server says: {data.decode('utf-8')}")

            data = s.recv(1024)
            action = input(data.decode('utf-8')).lower()
            s.sendall(action.encode('utf-8'))

            if action == 'calc':
                data = s.recv(1024)
                expression = input(data.decode('utf-8'))
                s.sendall(expression.encode('utf-8'))
                result = s.recv(1024)
                print(result.decode('utf-8'))

            elif action == 'file_transfer':
                filename_to_send = input("Enter path of file to send: ").strip()
                if not os.path.exists(filename_to_send):
                    print("File not found.")
                    return

                s.recv(1024)  # receive server prompt
                s.sendall(os.path.basename(filename_to_send).encode('utf-8'))

                confirmation = s.recv(1024).decode('utf-8')
                if confirmation == "READY":
                    print("Server is ready. Sending file...")

                    with open(filename_to_send, 'rb') as f:
                        while True:
                            bytes_read = f.read(1024)
                            if not bytes_read:
                                break
                            s.sendall(bytes_read)

                    s.shutdown(socket.SHUT_WR)  # signals server that file sending is done
                    final_msg = s.recv(1024).decode('utf-8')
                    print(final_msg)
                else:
                    print(f"Server error: {confirmation}")

            else:
                print("Invalid action received from server.")

        except ConnectionRefusedError:
            print("Connection failed. Make sure the server is running and IP is correct.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_client()
