import http.server
import os
import socket
import sys
import webbrowser

PORT = 8765
LAN = "--lan" in sys.argv


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map, **{
        ".wasm": "application/wasm",
        ".pck": "application/octet-stream",
        ".js": "text/javascript",
        ".json": "application/json",
        ".webmanifest": "application/manifest+json",
    })


def lan_address():
    try:
        probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        probe.connect(("8.8.8.8", 80))
        address = probe.getsockname()[0]
        probe.close()
        return address
    except OSError:
        return None


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    host = "0.0.0.0" if LAN else "127.0.0.1"
    server = http.server.ThreadingHTTPServer((host, PORT), Handler)
    local_url = "http://127.0.0.1:%d/index.html" % PORT
    print("本机试玩: %s" % local_url)
    if LAN:
        address = lan_address()
        if address:
            print("手机访问（同一 Wi-Fi）: http://%s:%d/index.html" % (address, PORT))
        print("首次运行时 Windows 防火墙若弹窗，请勾选“专用网络”并允许访问。")
    print("按 Ctrl+C 停止服务。")
    if not LAN:
        webbrowser.open(local_url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
