from flask import Flask
from Models import db, Streamers


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///database\\streamers.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

@app.route("/")
def home():
    return "<h1>Hello, World! Desde Appi.py de DimasApiRestSqlite</h1>"

    

@app.route("/api/streamers", methods=["GET"])
def getStreamers():
    
    return "<h1>Hello, Todos los Streamers de Base de Datos</h1>"
    streamer = Streamers.query.all()
    print(streamer)

if __name__ == "__main__":
    app.run(debug=True, port=4000)

