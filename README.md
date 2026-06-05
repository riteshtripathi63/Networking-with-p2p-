# Decentralized Peer-to-Peer (P2P) Mesh Network Node

A lightweight, concurrent Peer-to-Peer (P2P) communication architecture built completely from scratch using Python and low-level Socket Programming. 

This project demonstrates the fundamentals of distributed systems by eliminating the traditional centralized server dependency, allowing every node to simultaneously operate as both a client and a server (Servent).

## 🚀 Core Engineering Features
- **Decentralized Architecture:** No single point of failure; nodes link up directly as symmetric network peers.
- **Asymmetric Concurrency:** Utilizes background multi-threading via the `threading` library to handle real-time socket listeners without blocking user terminal inputs.
- **Dynamic Data Routing:** Packages string inputs into structured data frames, handles network-to-host byte streams, and broadcasts packets across active network topology neighbors over TCP/IP.
- **Terminal UI Synchronization:** Implements carriage-return parsing to handle asynchronous incoming data streams cleanly without degrading terminal input stability.

## 🛠️ Technical Stack
- **Language:** Python 3.x
- **Networking APIs:** Low-level `socket` library (TCP/IP transport protocol wrapper)
- **Concurrency Model:** Multi-threaded Execution (`POSIX-like threading mapping`)

## 💻 How to Run and Test Locally

To simulate a localized distributed network topology, follow these steps using multiple terminal instances:

### Step 1: Initialize the Underlay Master Node (Node 1)
Boot up the initial node on an isolated port (e.g., `5001`):
```bash
python p2p.py 5001
```

### Step 2: Scale the Network (Node 2)
Open a separate terminal window, boot a second node on a different port (e.g., `5002`), and dynamically route it to connect directly into the active mesh network via Node 1:
```bash
python p2p.py 5002 5001
```

### Step 3: Broadcast Network Packets
Type any message into the terminal prompt of either node. The underlying socket layer will instantly encode, route, and broadcast the packet across the active connection pipeline to the neighboring terminal screen.
