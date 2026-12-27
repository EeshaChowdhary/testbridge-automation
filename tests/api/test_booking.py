import pytest
import requests

BASE = "https://restful-booker.herokuapp.com"
HEADERS = {"Accept": "application/json"}
BOOKING = {
    "firstname": "Test",
    "lastname": "User",
    "totalprice": 1500,
    "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
    "additionalneeds": "Breakfast",
}


def call(method, path, **kwargs):
    kwargs.setdefault("headers", HEADERS)
    return requests.request(method, f"{BASE}{path}", timeout=30, **kwargs)


@pytest.fixture
def auth_headers():
    response = call("POST", "/auth", json={"username": "admin", "password": "password123"})
    return {**HEADERS, "Cookie": f"token={response.json()['token']}"}


@pytest.fixture
def booking_id(auth_headers):
    response = call("POST", "/booking", json=BOOKING)
    assert response.status_code == 200
    new_id = response.json()["bookingid"]
    yield new_id
    call("DELETE", f"/booking/{new_id}", headers=auth_headers)  # cleanup


def test_health_check():
    assert call("GET", "/ping").status_code == 201


def test_get_created_booking(booking_id):
    response = call("GET", f"/booking/{booking_id}")
    assert response.status_code == 200
    assert response.json() == BOOKING


def test_update_booking(booking_id, auth_headers):
    changed = {**BOOKING, "totalprice": 2000}
    response = call("PUT", f"/booking/{booking_id}", json=changed, headers=auth_headers)
    assert response.status_code == 200
    assert call("GET", f"/booking/{booking_id}").json()["totalprice"] == 2000


def test_update_without_token_is_rejected(booking_id):
    response = call("PUT", f"/booking/{booking_id}", json=BOOKING)
    assert response.status_code == 403


def test_delete_booking(booking_id, auth_headers):
    response = call("DELETE", f"/booking/{booking_id}", headers=auth_headers)
    assert response.status_code == 201
    assert call("GET", f"/booking/{booking_id}").status_code == 404


def test_bad_credentials_get_no_token():
    response = call("POST", "/auth", json={"username": "admin", "password": "wrong"})
    assert "token" not in response.json()