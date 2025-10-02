from flask import Flask
from routes.create import Create
from routes.Get import get
from routes.Edit import edit
from routes.delete import Delete
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

app.secret_key = 'TODO@1'

app.register_blueprint(get , url_prefix='/api')
app.register_blueprint(Create , url_prefix='/api')
app.register_blueprint(edit , url_prefix='/api' )
app.register_blueprint(Delete , url_prefix='/api')


if __name__ == "__main__":
    app.run(debug=True)