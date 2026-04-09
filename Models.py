from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class Streamers(db.Model):
    rowid = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))
    subs = db.Column(db.Integer)
    followers = db.Column(db.Integer)

    def __str__(self):
        return "\nNombre: {}. subs: {}. Followers: {}.format\n"
        (
            self.name,
            self.subs,
            self.followers
        ) 
        