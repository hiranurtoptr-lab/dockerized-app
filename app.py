import platform
import socket

from flask import Flask

app = Flask(__name__)


@app.route("/")
def ana_sayfa():
    return f"""
    <meta charset="utf-8">
    <h1>Hiranur'un Sistem Sayfası</h1>
    <p>Bilgisayar adı: {socket.gethostname()}</p>
    <p>İşletim sistemi: {platform.system()}</p>
    <p>Python sürümü: {platform.python_version()}</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
