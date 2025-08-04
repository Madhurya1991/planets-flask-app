from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String, Float
import os
import secrets
from flask_marshmallow import Marshmallow
from flask_jwt_extended import JWTManager, jwt_required, create_access_token
from flask_mail import Mail, Message
# from dotenv import load_dotenv

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
# load_dotenv()

# secret = secrets.token_urlsafe(16)
# app.config['SECRET_`KEY'] = secret

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///" + os.path.join(basedir,"planets.db")
app.config["JWT_SECRET_KEY"] = os.environ["JWT_SECRET_KEY"]
app.config["MAIL_SERVER"] = os.environ["MAIL_SERVER"]
app.config['MAIL_PORT'] = os.environ["MAIL_PORT"]
app.config["MAIL_USERNAME"] = os.environ["MAIL_USERNAME"]
app.config["MAIL_PASSWORD"] = os.environ["MAIL_PASSWORD"]
app.config['MAIL_USE_TLS'] = os.environ["MAIL_USE_TLS"]
app.config['MAIL_USE_SSL'] = os.environ["MAIL_USE_SSL"]

db = SQLAlchemy(app)
ma = Marshmallow(app)
jwt = JWTManager(app)
mail = Mail(app)


@app.cli.command('db_create')
def db_create():
    db.create_all()
    print("Database created successfully!")

@app.cli.command('db_drop')
def db_drop():
    db.drop_all()
    print("Database dropped successfully!")

@app.cli.command('db_seed')
def db_seed():
    mercury = Planet(planet_name="Mercury", planet_type="Terrestrial", home_star="Sun",
                    mass=3.330e34, radius=2439.7, distance=57.91)
    venus = Planet(planet_name="Venus", planet_type="Terrestrial", home_star="Sun",
                   mass=4.867e24, radius=6051.8, distance=108.2)
    earth = Planet(planet_name="Earth", planet_type="Terrestrial", home_star="Sun",
                   mass=5.972e24, radius=6371.0, distance=149.6)
    mars = Planet(planet_name="Mars", planet_type="Terrestrial", home_star="Sun",
                 mass=6.417e23, radius=3389.5, distance=227.9)
    jupiter = Planet(planet_name="Jupiter", planet_type="Gas Giant", home_star="Sun",
                     mass=1.898e27, radius=69911, distance=778.5)
    saturn = Planet(planet_name="Saturn", planet_type="Gas Giant", home_star="Sun",
                    mass=5.683e26, radius=58232, distance=1433.5)
    db.session.add(mercury)
    db.session.add(venus)
    db.session.add(earth)
    db.session.add(mars)
    db.session.add(jupiter)
    db.session.add(saturn)

    test_user = User(first_name="John", last_name="Doe", email="abc@gmail.com", password="password123")
    db.session.add(test_user)
    db.session.commit()
    print("Database seeded successfully!")


@app.route('/')
def index():
    """Function returning."""
    return "Welcome to the Planatery API App!"


@app.route('/simple')
def simple():
    return jsonify(message="Welcome to the Planatery API App!")


@app.route('/parameters')
def parameters():
    name = request.args.get('name')
    age = int(request.args.get('age'))
    if age < 18:
        return jsonify(message="Sorry " + name + " is not old enough!"), 401
    else:
        return jsonify(message="Welcome " + name + ", you are old enough")


@app.route('/url_variables/<string:name>/<int:age>')
def url_variables(name:str, age:int):
    if age < 18:
        return jsonify(message="Sorry " + name + " is not old enough!"), 401
    else:
        return jsonify(message="Welcome " + name + ", you are old enough")


@app.route('/act/<string:x>/<string:y>')
def act(x:str,y:str):
    return jsonify(result=x+y)


@app.route('/planets', methods=['GET'])
def get_planets():
    planets_list = Planet.query.all()
    result = planets_schema.dump(planets_list)
    return jsonify(planets=result)
    # return jsonify(planets=[{
    #     'planet_id': planet.planet_id,
    #     'planet_name': planet.planet_name,
    #     'planet_type': planet.planet_type,
    #     'home_star': planet.home_star,
    #     'mass': planet.mass,
    #     'radius': planet.radius,
    #     'distance': planet.distance,
    #     'description': planet.description
    # } for planet in planets_list])


@app.route('/register', methods=["POST"])
def register():
    email = request.form["email"]
    test = User.query.filter_by(email=email).first()
    if test:
        return jsonify(message="User already exists!"), 409
    else:
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        password = request.form["password"]
        new_user = User(first_name=first_name, last_name=last_name, email=email, password=password)
        db.session.add(new_user)
        db.session.commit()
        return jsonify(message="User registered successfully!"), 201
    
@app.route('/login', methods=["POST"])
def login():
    if request.is_json:
        email = request.json.get("email", None)
        password = request.json.get("password", None)
    else:
        email = request.form["email"]
        password = request.form["password"]
    user = User.query.filter_by(email=email, password=password).first()
    if user:
        access_token = create_access_token(identity=email)
        return jsonify(message="Login successful!", access_token=access_token), 200
    else:
        return jsonify(message="Invalid credentials!"), 401


@app.route('/retrieve_password/<string:email>', methods=["GET"])
def retrieve_password(email: str):
    print("email = ", email)
    user = User.query.filter_by(email=email).first()
    if user:
        msg = Message(subject="Your Password is:" + user.password,
                      sender="admin@planet-api.com",
                        recipients=[email])
        mail.send(msg)
        return jsonify(message="Password sent to your email!"), 200
    else:
        return jsonify(message="User not found!"), 404
    
@app.route('/planet_details/<int:planet_id>', methods=["GET"])
def planet_details(planet_id: int):
    planet = Planet.query.filter_by(planet_id=planet_id).first()
    if planet:
        result = planet_schema.dump(planet)
        return jsonify(planet=result), 200
    else:
        return jsonify(message="Planet not found!"), 404
    
@app.route('/add_planet', methods=["POST"])
@jwt_required()
def add_planet():
    if request.is_json:
        planet_name = request.json.get("planet_name", None)
        planet = Planet.query.filter_by(planet_name=planet_name).first()
        if planet:
            return jsonify(message="Planet already exists!"), 409
        planet_type = request.json.get("planet_type", None)
        home_star = request.json.get("home_star", None)
        mass = request.json.get("mass", None)
        radius = request.json.get("radius", None)
        distance = request.json.get("distance", None)
        description = request.json.get("description", None)
    else:
        planet_name = request.form["planet_name"]
        planet = Planet.query.filter_by(planet_name=planet_name).first()
        if planet:
            return jsonify(message="Planet already exists!"), 409
        planet_type = request.form["planet_type"]
        home_star = request.form["home_star"]
        mass = float(request.form["mass"])
        radius = float(request.form["radius"])
        distance = float(request.form["distance"])
        description = request.form["description"]

    new_planet = Planet(planet_name=planet_name, planet_type=planet_type, home_star=home_star,
                        mass=mass, radius=radius, distance=distance, description=description)
    db.session.add(new_planet)
    db.session.commit()
    return jsonify(message="Planet added successfully!"), 201


@app.route('/update_planet/', methods=["PUT"])
@jwt_required()
def update_planet():
    planet_id = int(request.form["planet_id"])
    planet = Planet.query.filter_by(planet_id=planet_id).first()
    if planet:
        planet.planet_name = request.form["planet_name"]
        planet.planet_type = request.form["planet_type"]
        planet.home_star = request.form["home_star"]
        planet.mass = float(request.form["mass"])
        planet.radius = float(request.form["radius"])
        planet.distance = float(request.form["distance"])
        db.session.commit()
        return jsonify(message="Planet updated successfully!"), 202
    else:
        return jsonify(message="Planet not found!"), 404

@app.route('/delete_planet/<int:planet_id>', methods=["DELETE"])
@jwt_required()
def delete_planet(planet_id: int):
    planet = Planet.query.filter_by(planet_id=planet_id).first()
    if planet:
        db.session.delete(planet)
        db.session.commit()
        return jsonify(message="Planet deleted successfully!"), 202
    else:
        return jsonify(message="Planet not found!"), 404

# DB models
class User(db.Model):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

class Planet(db.Model):
    __tablename__ = "planets"
    planet_id = Column(Integer, primary_key=True)
    planet_name = Column(String, unique=True)
    planet_type = Column(String)
    home_star = Column(String)
    mass = Column(Float)
    radius = Column(Float)
    distance = Column(Float)
    description = Column(String)

class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = User
        load_instance = True
        # Optionally, only include certain fields:
        fields = ('id', 'first_name', 'last_name', 'email')

class PlanetSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Planet
        load_instance = True
        fields = ('planet_id', 'planet_name', 'planet_type', 'home_star', 'mass', 'radius', 'distance', 'description')

user_schema = UserSchema()
users_schema = UserSchema(many=True)
planet_schema = PlanetSchema()
planets_schema = PlanetSchema(many=True)

if __name__ == "__main__":
    app.run(debug=True, port=5050)
