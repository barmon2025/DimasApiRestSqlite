
#  https://www.youtube.com/watch?v=4fcStD9kLcI

from flask import Flask, jsonify, request
from Models import db, Streamers
from logging import exception

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///database\\streamers.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

@app.route("/")
def home():
    return "<h1>Hello, World! Desde Appi.py de DimasApiRestSqlite</h1>"

@app.route("/api/streamers", methods=["GET"])
def getStreamers():
    try:
        streamers = Streamers.query.all()
        toReturn= [streamer.serialize() for streamer in streamers]
        return jsonify(toReturn), 200
    except Exception:
        exception(["[SERVER]: ERROR -->"])
        print("[Ejecuntando (try:excetp) server]: Error")
        return jsonify({"message": "Error al obtener los Streamers"}), 500
    
    #return "<h1>Hello, Todos los Streamers de Base de Datos</h1>"

@app.route("/api/streamer", methods=["GET"])

def getStreamerByName():
    try:
        nameStreamer = request.args["name"]
        streamer = Streamers.query.filter_by(name=nameStreamer).first()
        if not streamer:
            return jsonify({"message": "Streamer no encontrado"}), 200
    except Exception:
        exception(["[SERVER]: ERROR -->"])
        print("[Ejecuntando (try:excetp) server]: Error")
        return jsonify(), 500


@app.route("/api/findstreamer", methods=["GET"])
def getStreamer():
    try:
        fields = {}
        if "name" in request.args:
            fields["name"] = request.args["name"]
        if "subs" in request.args:
            fields["subs"] = request.args["subs"]
        if "followers" in request.args:
            fields["followers"] = request.args["followers"]
        streamer = Streamers.query.filter_by(**fields).first()
        if not streamer:
            return jsonify({"message": "Streamer no existe"}), 200
        else:
            return jsonify(streamer.serialize()), 200
    except Exception:
        exception(["[SERVER]: ERROR -->"])
        return jsonify({"message": "Ha ocurrido un error"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=4000)
