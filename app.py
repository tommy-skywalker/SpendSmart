from flask import Flask
from flask_cors import CORS
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

@app.route('/')
def index():
    return {'message': 'SpendSmart API', 'version': '1.0.0'}

if __name__ == '__main__':
    app.run(debug=True, port=5000)

