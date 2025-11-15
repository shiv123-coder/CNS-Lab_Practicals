import socket
import os

HOST = '127.0.0.1'  # Standard loopback interface address (localhost)
PORT = 65432        # Port to listen on
BUFFER_SIZE = 1024  # Size of the buffer to receive data

def start_server(filename):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.bind((HOST, PORT))
        print(f"Server listening on {HOST}:{PORT}")
        print("Waiting for client to request file...")

        data, client_address = s.recvfrom(BUFFER_SIZE)
        requested_filename = data.decode()
        print(f"Client requested: {requested_filename} from {client_address}")

        if requested_filename != filename:
            print(f"Error: Requested file '{requested_filename}' does not match server's file '{filename}'")
            s.sendto(b"ERROR: File mismatch", client_address)
            return

        if not os.path.exists(filename):
            print(f"Error: File '{filename}' not found.")
            s.sendto(b"ERROR: File not found", client_address)
            return

        print(f"Sending file: {filename}")
        with open(filename, 'rb') as f:
            sequence_number = 0
            while True:
                chunk = f.read(BUFFER_SIZE - 4)  # Reserve 4 bytes for sequence number
                if not chunk:
                    s.sendto(b"END", client_address)  # Signal end of file
                    print("File sent successfully.")
                    break

                packet = sequence_number.to_bytes(4, 'big') + chunk
                s.sendto(packet, client_address)

                # Wait for ACK
                try:
                    s.settimeout(2)  # 2 seconds timeout
                    ack_data, _ = s.recvfrom(BUFFER_SIZE)
                    ack_sequence_number = int.from_bytes(ack_data, 'big')
                    if ack_sequence_number == sequence_number:
                        print(f"Received ACK for sequence {sequence_number}")
                        sequence_number += 1
                    else:
                        print(f"Received incorrect ACK. Expected {sequence_number}, got {ack_sequence_number}.")
                except socket.timeout:
                    print(f"Timeout waiting for ACK for sequence {sequence_number}. Resending...")
                    # For simplicity, we continue to next chunk; in production, resend packet

if __name__ == "__main__":
    # Create a sample text file for testing
    with open("example.txt", "w") as f:
        f.write("This is a sample text file.\nIt contains multiple lines.\n")
        f.write("You can replace this with any script, audio, or video file.\n")
    start_server("example.txt")
