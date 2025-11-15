import socket
import os

HOST = '0.0.0.0'
PORT = 65432

def handle_calculator(conn):
    conn.sendall(b"Enter expression (e.g., '10 + 5'): ")
    try:
        expression = conn.recv(1024).decode('utf-8').strip()
        if not expression:
            return
        result = eval(expression)
        conn.sendall(f"Result: {result}".encode('utf-8'))
    except Exception as e:
        conn.sendall(f"Error: {e}".encode('utf-8'))

def handle_file_transfer(conn):
    conn.sendall(b"Enter filename to save: ")
    filename = conn.recv(1024).decode('utf-8').strip()
    if not filename:
        return
    try:
        conn.sendall(b"READY")
        save_name = f"received_{filename}"
        print(f"Receiving file '{save_name}'...")

        with open(save_name, 'wb') as f:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                f.write(data)

        print(f"File '{save_name}' received successfully.")
        conn.sendall(f"File '{save_name}' received successfully.".encode('utf-8'))

    except Exception as e:
        print(f"Error: {e}")
        conn.sendall(f"Error during file transfer: {e}".encode('utf-8'))

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Server listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            with conn:
                print(f"Connected by {addr}")
                conn.sendall(b"HELLO, CLIENT!")
                print("Said hello to client.")
                conn.sendall(b"\nChoose action: 'calc' or 'file_transfer': ")
                action = conn.recv(1024).decode('utf-8').strip().lower()
                if action == 'calc':
                    handle_calculator(conn)
                elif action == 'file_transfer':
                    handle_file_transfer(conn)
                else:
                    conn.sendall(b"Invalid action.")
                print(f"Connection with {addr} closed.")

if __name__ == "__main__":
    run_server()
