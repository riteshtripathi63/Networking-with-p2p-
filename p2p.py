import socket
import threading
import sys

class P2PNode:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.peers = []  # Stores (ip, port) of connected neighbor nodes

    def start_server(self):
        """Starts listening for incoming connections from other P2P nodes."""
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((self.host, self.port))
        server.listen(5)
        print(f"[*] Node actively listening on {self.host}:{self.port}")

        while True:
            client_sock, addr = server.accept()
            # Handle each incoming peer connection in a separate thread
            threading.Thread(target=self.handle_peer, args=(client_sock,), daemon=True).start()

    def handle_peer(self, client_sock):
        """Receives and broadcasts incoming network messages."""
        while True:
            try:
                data = client_sock.recv(1024).decode('utf-8')
                if not data:
                    break
                print(f"\n[Incoming Packet] {data}")
            except:
                break
        client_sock.close()

    def connect_to_peer(self, peer_host, peer_port):
        """Dynamically links this node to an underlay neighbor network node."""
        try:
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect((peer_host, peer_port))
            self.peers.append(client)
            print(f"[*] Connected successfully to peer node {peer_host}:{peer_port}")
        except Exception as e:
            print(f"[!] Unable to connect to peer: {e}")

    def broadcast_message(self, message):
        """Routes data packets across all active peer connections."""
        for peer in self.peers:
            try:
                peer.send(f"Node({self.port}): {message}".encode('utf-8'))
            except:
                self.peers.remove(peer)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python p2p_node.py <YOUR_PORT> [NEIGHBOR_PORT]")
        sys.exit()

    my_port = int(sys.argv[1])
    node = P2PNode('127.0.0.1', my_port)
    
    # Run the server network listener in the background
    threading.Thread(target=node.start_server, daemon=True).start()

    # If a neighbor port is passed, connect to it instantly
    if len(sys.argv) == 3:
        neighbor_port = int(sys.argv[2])
        node.connect_to_peer('127.0.0.1', neighbor_port)

    # Interactive prompt to route network messages
    while True:
        msg = input("Type routing message: ")
        if msg.lower() == 'exit':
            break
        node.broadcast_message(msg)
