import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437

def jalankan_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"[SERVER] Server berjalan di {HOST}:{PORT}")
    print("[SERVER] Menunggu koneksi dari client...\n")

    conn, addr = server.accept()
    print(f"[SERVER] Client terhubung dari {addr}\n")

    with conn:
        while True:
            data = conn.recv(1024)

            if not data:
                print("[SERVER] Koneksi ditutup oleh client.")
                break

            pesan = data.decode()
            print(f"[SERVER] Menerima: {pesan}")

            if pesan.lower() == "bye":
                balasan = "Sampai jumpa client!"
                conn.sendall(balasan.encode())
                print("[SERVER] Server ditutup.")
                break
            else:
                balasan = f"Pesan diterima server: {pesan}"
                conn.sendall(balasan.encode())

    server.close()

def jalankan_client():
    time.sleep(1)

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    print(f"[CLIENT] Terhubung ke server {HOST}:{PORT}")
    print("Ketik pesan. Ketik 'bye' untuk keluar.\n")

    while True:
        pesan = input("[CLIENT] Masukkan pesan: ")
        client.sendall(pesan.encode())

        data = client.recv(1024)
        print(f"[CLIENT] Balasan server: {data.decode()}")

        if pesan.lower() == "bye":
            break

    client.close()

server_thread = threading.Thread(target=jalankan_server, daemon=True)
server_thread.start()

jalankan_client()