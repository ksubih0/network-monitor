import requests
import socket

print(socket.gethostbyname("google.com"))

r = requests.get("https://google.com")
print(r.status_code)

s = socket.socket()
s.settimeout(3)

try:
    s.connect(("8.8.8.8", 53))
    print("port open")
except:
    print("port closed")
    
with open("results.txt", "a") as f:
    f.write("checked google.com\n")