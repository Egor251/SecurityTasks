BASE_HTML = """<!DOCTYPE html>
<html>
<head>
    <title>Secure Bank System</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div class="container">
        <div class="login-box">
            <h2>🔐 Secure Bank Login</h2>
            <form method="POST">
                <p>Enter numeric PIN code:</p>
                <input type="text" name="pin" value="{value}" autofocus>
                <br>
                <input type="submit" value="Access Account">
            </form>
            <div class="error">{error}</div>
            <div class="success">{success}</div>
        </div>

        <div class="admin-logs">
            <h3>📊 System Logs (Admin Only)</h3>
            <pre>{logs}</pre>
        </div>
    </div>
</body>
</html>"""