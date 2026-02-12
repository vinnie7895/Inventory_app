from flask import Flask
from routes import main 
from logger import setup_logger

app = Flask(__name__)
setup_logger()
app.register_blueprint(main)

if __name__ == "__main__":
    app.run(debug=True)

