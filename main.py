import socket

HOST = 'localhost'
PORT = 8080

putanja = input("unesite putanju do slike ").strip()

with open(putanja, "rb") as f:
    podaci = f.read();

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    s.sendall(len(podaci).to_bytes(8, 'big'))
    s.sendall(podaci)
    print("Slika poslata")

    velicina = int.from_bytes(s.recv(8), 'big')

    primljeno = b""
    while len(primljeno) < velicina:
        paket = s.recv(4096)
        if not paket:
            break
        primljeno += paket

    with open("crno_bela.png", "wb") as f:
        f.write(primljeno)

    print("Crno-bela slika sacuvan kao 'crno_bela.png'")