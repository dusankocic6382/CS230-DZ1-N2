
import socket
from PIL import Image
import io

HOST = 'localhost'
PORT = 8080

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()
print("Server up..")

while True:
    conn, addr = server.accept()
    with conn:
        velicina = int.from_bytes(conn.recv(8), 'big')
        print(f"Primljena slika, velicine {velicina} bajtova")

        podaci = b""
        while len(podaci) < velicina:
            paket = conn.recv(4096)
            if not paket:
                break
            podaci += paket

        #pretravanje u crn belu
        slika = Image.open(io.BytesIO(podaci))
        cb_slika = slika.convert("L")

        izlaz = io.BytesIO()
        cb_slika.save(izlaz, format="PNG")
        cb_bajtovi = izlaz.getvalue()

        conn.sendall(len(cb_bajtovi).to_bytes(8, 'big'))
        conn.sendall(cb_bajtovi)
        print("Crno bela slika poslata")


