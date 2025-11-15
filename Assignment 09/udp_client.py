import socket

HOST = '127.0.0.1'  # The server's IP address
PORT = 65432        # The server's port
BUFFER_SIZE = 1024  # Size of the buffer to receive data

def start_client(filename_to_request, output_filename):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(2)  # Timeout for receiving data
        print(f"Requesting file: {filename_to_request}")
        s.sendto(filename_to_request.encode(), (HOST, PORT))

        with open(output_filename, 'wb') as f:
            expected_sequence_number = 0
            while True:
                try:
                    data, _ = s.recvfrom(BUFFER_SIZE)

                    if data == b"END":
                        print("File transfer complete.")
                        break
                    elif data.startswith(b"ERROR"):
                        print(f"Server error: {data.decode()}")
                        break

                    received_sequence_number = int.from_bytes(data[:4], 'big')
                    chunk = data[4:]

                    if received_sequence_number == expected_sequence_number:
                        f.write(chunk)
                        s.sendto(expected_sequence_number.to_bytes(4, 'big'), (HOST, PORT))
                        print(f"Received and acknowledged sequence {expected_sequence_number}")
                        expected_sequence_number += 1
                    else:
                        # Out-of-order packet
                        print(f"Out-of-order packet. Expected {expected_sequence_number}, got {received_sequence_number}. Sending ACK for expected...")
                        s.sendto(expected_sequence_number.to_bytes(4, 'big'), (HOST, PORT))

                except socket.timeout:
                    print("Timeout receiving data. Server might be done or network issue.")
                    break
                except ConnectionResetError:
                    print("Connection reset by server.")
                    break

if __name__ == "__main__":
    start_client("example.txt", "received_example.txt")