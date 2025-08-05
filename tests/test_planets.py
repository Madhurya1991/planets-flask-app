# Commands used to run the tests:

# To run individual tests and show print output, use:
# pytest -s tests/test_planets.py::test_retrieve_password_found

# To run all tests:
# pytest tests

import pytest
import os
import tempfile
from app import app, db, User, Planet
from flask_jwt_extended import create_access_token


@pytest.fixture
def client():
    # Use a test config
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"  # in-memory DB
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    with app.test_client() as client:
        with app.app_context():
            db.create_all()  # Create fresh tables
            yield client     # Run the test
            db.session.remove()
            db.drop_all()  

@pytest.fixture
def create_user():
    user = User(first_name="Test", last_name="User", email="test@example.com", password="password123")
    db.session.add(user)
    db.session.commit()
    return user

@pytest.fixture
def jwt_token(create_user):
    return create_access_token(identity=create_user.email)

def test_registration(client):
    response = client.post("/register", data={
        "email": "test@test.com",
        "password": "testpassword",
        "first_name": "Test",
        "last_name": "User"
    })
    assert response.status_code == 201

def test_login_success(client, create_user):
    response = client.post("/login", json={"email": "test@example.com", "password": "password123"})
    assert response.status_code == 200
    assert "access_token" in response.get_json()

def test_login_failure(client):
    response = client.post("/login", json={"email": "wrong@example.com", "password": "badpass"})
    assert response.status_code == 401


def test_retrieve_password_found(client, create_user, mocker):
    # mock_mail = mocker.patch("app.mail.send", return_value=True)
    mock_mail = mocker.patch("app.app.mail.send")
    response = client.get(f"/retrieve_password/{create_user.email}")
    assert response.status_code == 200
    assert b"Password sent to your email" in response.data
    mock_mail.assert_called_once()

def test_retrieve_password_not_found(client):
    response = client.get("/retrieve_password/unknown@example.com")
    assert response.status_code == 404

def test_add_planet_success(client, jwt_token):
    headers = {"Authorization": f"Bearer {jwt_token}"}
    response = client.post("/add_planet", json={
        "planet_name": "Earth",
        "planet_type": "Terrestrial",
        "home_star": "Sun",
        "mass": 5.97,
        "radius": 6371,
        "distance": 1,
        "description": "Our home"
    }, headers=headers)
    assert response.status_code == 201

def test_add_planet_duplicate(client, jwt_token):
    headers = {"Authorization": f"Bearer {jwt_token}"}
    client.post("/add_planet", json={
        "planet_name": "Earth",
        "planet_type": "Terrestrial",
        "home_star": "Sun",
        "mass": 5.97,
        "radius": 6371,
        "distance": 1,
        "description": "Our home"
    }, headers=headers)
    response = client.post("/add_planet", json={
        "planet_name": "Earth",
        "planet_type": "Gas",
        "home_star": "Alpha",
        "mass": 100,
        "radius": 10000,
        "distance": 2,
        "description": "Another Earth"
    }, headers=headers)
    assert response.status_code == 409

def test_get_planet_details(client, jwt_token):
    headers = {"Authorization": f"Bearer {jwt_token}"}
    planet = Planet(
        planet_name="Mars",
        planet_type="Terrestrial",
        home_star="Sun",
        mass=0.642,
        radius=3389,
        distance=1.5,
        description="The Red Planet"
    )
    db.session.add(planet)
    db.session.commit()

    response = client.get(f"/planet_details/{planet.planet_id}", headers=headers)
    assert response.status_code == 200
    assert response.get_json()["planet"]["planet_name"] == "Mars"

def test_get_planet_details_not_found(client):
    response = client.get("/planet_details/999")
    assert response.status_code == 404

def test_update_planet_success(client, jwt_token):
    headers = {"Authorization": f"Bearer {jwt_token}"}
    planet = Planet(
        planet_name="Venus",
        planet_type="Terrestrial",
        home_star="Sun",
        mass=4.87,
        radius=6052,
        distance=0.72,
        description="Hot planet"
    )
    db.session.add(planet)
    db.session.commit()

    response = client.put("/update_planet/", data={
        "planet_id": planet.planet_id,
        "planet_name": "Venus Updated",
        "planet_type": "Updated Type",
        "home_star": "Updated Star",
        "mass": 4.88,
        "radius": 6053,
        "distance": 0.73
    }, headers=headers)
    assert response.status_code == 202
    assert Planet.query.get(planet.planet_id).planet_name == "Venus Updated"

def test_update_planet_not_found(client, jwt_token):
    headers = {"Authorization": f"Bearer {jwt_token}"}
    response = client.put("/update_planet/", data={
        "planet_id": 999,
        "planet_name": "Missing",
        "planet_type": "Type",
        "home_star": "Star",
        "mass": 1.0,
        "radius": 1.0,
        "distance": 1.0
    }, headers=headers)
    assert response.status_code == 404

def test_delete_planet_success(client, jwt_token):
    headers = {"Authorization": f"Bearer {jwt_token}"}
    planet = Planet(
        planet_name="Jupiter",
        planet_type="Gas Giant",
        home_star="Sun",
        mass=1898,
        radius=69911,
        distance=5.2,
        description="Largest planet"
    )
    db.session.add(planet)
    db.session.commit()

    response = client.delete(f"/delete_planet/{planet.planet_id}", headers=headers)
    assert response.status_code == 202
    assert Planet.query.get(planet.planet_id) is None

def test_delete_planet_not_found(client, jwt_token):
    headers = {"Authorization": f"Bearer {jwt_token}"}
    response = client.delete("/delete_planet/999", headers=headers)
    assert response.status_code == 404
