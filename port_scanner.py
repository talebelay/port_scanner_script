import socket

services = {
  21: "FTP",
  22: "SSH",
  23: "Telnet",
  25: "SMTP",
  53: "DNS",
  80: "HTTP",
  110: "POP3",
  143: "IMAP",
  443: "HTTPS",
  3306: "MySQL",
  8080: "HTTP-Alt"
}

def scan_port(host, port):
    s = socket.socket()
    s.settimeout(0.01)
    try:
        s.connect((host, port))
        return True
    except:
        return False
    finally:
        s.close()

def scan_range(host, start, end):
    open_ports = 0
    print(f"Starting scan on {host}...")
    for port in range(start, end+1):
        if scan_port(host, port):
            service = services.get(port, "unknown")
            print(f"Port {port} is OPEN ---> {service}")
            open_ports += 1
    print("Scan complete.")
    print(f"you have {open_ports} ports open in the port range {start} - {end}")

scan = True

while scan:
  print("""
        ====================================
          Educational TCP Port Scanner
        ====================================
        """)
  
  answer = input("Do you want to scan for open ports[y/n]: ").strip().lower()
  if answer == "y":
      scan == True
  else:
      break

  try:
      host = input("What is the host ip?: ").strip()
      socket.gethostbyname(host)
  except socket.gaierror:
      print("Invalid host. Please try again.")
      continue
  try:
      start = int(input("from which port do you want to start the scan?: ").strip())
  except ValueError:
      print("please try again with a valid input")
      continue
  try:
      end = int(input("upto which port do you want to do the scan?: ").strip())
  except ValueError:
      print("please try again with a valid input")
      continue


  if start > end:
      print("Start port cannot be greater than end port.")
  elif 1 <= start <= 65535 and 1 <= end <= 65535:
      scan_range(host, start, end)
  else:
      print("Please provide a valid range of ports")

