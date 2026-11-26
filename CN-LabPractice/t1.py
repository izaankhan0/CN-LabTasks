import socket

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

print(f"HostName: {hostname}")
print(f"IP_Address: {ip_address}")

ip_address = socket.gethostbyname("www.google.com")
print(f"{socket.gethostbyname("www.google.com")} : {ip_address}")