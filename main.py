from flask import Flask

from src.routes.products import bp as products_bp

app = Flask(__name__)
app.register_blueprint(products_bp)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
