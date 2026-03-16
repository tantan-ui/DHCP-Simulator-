DHCP Simulator (Python)
Overview

This project is a simple DHCP simulation written in Python.
It demonstrates how DHCP servers assign IP addresses to devices, manage lease times, and reclaim addresses when leases expire.

The simulator allows multiple clients to request IP addresses from a shared pool and includes functionality for lease expiration and renewal.

The goal of this project is to better understand how dynamic IP allocation works in real networks.

Features

- Dynamic IP assignment from a pool
- Lease time management
- Automatic cleanup of expired leases
- Lease extension before expiration
- Maximum device limit per IP
- Real-time assignment tracking
- Command-line interface for interaction

How It Works

1. The system generates a pool of available IP addresses.
2. A client (identified by a name) requests an IP address.
3. The simulator assigns an available IP from the pool.
4. Each assignment has a lease time.
5. When the lease expires:
  - the IP address becomes available again
  - the client is disconnected
6. Before expiration, users can extend their lease.

Commands

Inside the simulator you can use the following commands:

- show

Displays current IP assignments and usage.

- extend

Allows a client to extend their lease time.

- exit

Stops the simulator.

Any other input is treated as a client name requesting an IP address.

Example:

> Alice
Assigned 192.168.8.10 to 'Alice'
Technical Concepts Demonstrated

This project simulates several DHCP mechanisms:

- IP pool management
- Lease allocation
- Lease expiration
- Resource reuse
- Simple network client tracking

The program maintains two main structures:

  assignments → tracks which client has which IP
  ip_usage → tracks how many devices are using each IP

Lease expiration is handled through time comparisons and automatic cleanup.

Technologies

- Python
- Standard libraries:
  - datetime
  - random

No external dependencies are required.

Example Use Case

This project can be used to help students or beginners understand how DHCP servers dynamically assign IP addresses and manage network resources.

Future Improvements

Possible extensions include:

- MAC address tracking
- DHCP Discover / Offer / Request simulation
- IP reservation
- Web interface for visualization
- Logging system for network events

Author

Tan
Apprentice – Fachinformatiker für Anwendungsentwicklung
