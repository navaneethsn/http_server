import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(('', 8080))

server.listen(5)
print('waiting for connection...')

while True:
    conn, addr = server.accept()
    print('connected by', addr)
    try:

        req_data = conn.recv(1024).decode('utf-8')
        body = "<h1>Hello, World!</h1><p>My first HTTP server!</p>"
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html\r\n"
            f"Content-Length: {len(body)}\r\n"
            "\r\n"           # ← blank line! Required separator
            f"{body}"
        )
        conn.send(response.encode('utf-8'))
    except Exception as e:
        print('error:', e)
    finally:
        conn.close()