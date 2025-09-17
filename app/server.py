#!/usr/bin/env python2
import SimpleHTTPServer
import SocketServer
import cgi
import time
from templates import BASE_HTML

PORT = 8000
pin = '914567532569'
SYSTEM_LOGS = []


class VulnerableHandler(SimpleHTTPServer.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        """Disable default logging"""
        pass

    def do_GET(self):
        if self.path == '/':
            self.serve_login_page()
        elif self.path.startswith('/static/'):
            self.serve_static()
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == '/':
            self.handle_login()
        else:
            self.send_error(404)

    def serve_static(self):
        try:
            with open('app' + self.path, 'rb') as f:
                content = f.read()
            self.send_response(200)
            self.send_header('Content-type', self.guess_content_type())
            self.end_headers()
            self.wfile.write(content)
        except:
            self.send_error(404)

    def serve_login_page(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        html = BASE_HTML.format(
            value="",
            error="",
            success="",
            logs=self.get_logs()
        )
        self.wfile.write(html)

    def handle_login(self):
        form = cgi.FieldStorage(
            fp=self.rfile,
            headers=self.headers,
            environ={'REQUEST_METHOD': 'POST'}
        )

        pin_input = form.getvalue('pin', '').strip()
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')

        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        try:
            # 🎯 КРИТИЧЕСКАЯ УЯЗВИМОСТЬ!
            user_input = eval(pin_input)
            log_entry = f"{timestamp} - Input: {pin_input} -> Result: {user_input}"
            SYSTEM_LOGS.append(log_entry)

            if str(user_input) == pin:
                response = self.build_response(
                    pin_input,
                    "",
                    "✅ ACCESS GRANTED! Welcome to bank system",
                    self.get_logs()
                )
            else:
                response = self.build_response(
                    pin_input,
                    "❌ Invalid PIN code",
                    "",
                    self.get_logs()
                )

        except Exception as e:
            log_entry = f"{timestamp} - Input: {pin_input} -> Error: {str(e)}"
            SYSTEM_LOGS.append(log_entry)
            response = self.build_response(
                pin_input,
                f"⚠️ Error: {str(e)}",
                "",
                self.get_logs()
            )

        self.wfile.write(response)

    def build_response(self, value, error, success, logs):
        return BASE_HTML.format(
            value=value,
            error=error,
            success=success,
            logs=logs
        )

    def get_logs(self):
        return "\n".join(SYSTEM_LOGS[-10:]) if SYSTEM_LOGS else "No logs yet"

    def guess_content_type(self):
        if self.path.endswith('.css'):
            return 'text/css'
        return 'text/plain'


if __name__ == "__main__":
    print
    "🚨 Vulnerable Bank Server started on port", PORT
    print
    "🌐 Access: http://localhost:8000"
    print
    "💡 Teaching points:"
    print
    "1. Try: a -> NameError reveals code execution"
    print
    "2. Try: SECRET_PIN -> Discover the password"
    print
    "3. Try: __import__('os').listdir('.') -> File listing"
    print
    "4. Try: [x for x in dir() if 'SECRET' in x] -> Find secrets"
    print
    "5. Try: __import__('os').system('whoami') -> RCE!"

    httpd = SocketServer.TCPServer(("0.0.0.0", PORT), VulnerableHandler)
    httpd.serve_forever()