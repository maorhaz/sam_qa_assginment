import requests
import pytest

BASE_URL = "https://microcks.gin.dev.securingsam.io/rest/Reputation+API/1.0.0/domain/ranking"

TOKEN = "Token I_am_under_stress_when_I_test"

def test_score():
    response = requests.get(
        BASE_URL + "/google.com",
        headers={"Authorization": TOKEN}
    )

    assert response.status_code == 200

    data = response.json()
    score = data["reputation"]

    assert type(score) is int
    assert score >= 0
    assert score <= 100


@pytest.mark.parametrize("domain", [
    "google.com",
    "facebook.com",
    "suspicious.com",
    "high_risk.com",
])
def test_category(domain):
    response = requests.get(
        BASE_URL + "/" + domain,
        headers={"Authorization": TOKEN}
    )

    assert response.status_code == 200

    score = response.json()["reputation"]

    if score >= 71:
        category = "Safe"
    elif score >= 31:
        category = "Suspicious"
    else:
        category = "High Risk"

    assert category in ["Safe", "Suspicious", "High Risk"]


def test_200():
    response = requests.get(
        BASE_URL + "/google.com",
        headers={"Authorization": TOKEN}
    )
    assert response.status_code == 200


def test_400():
    response = requests.get(
        BASE_URL + "/",
        headers={"Authorization": TOKEN}
    )
    assert response.status_code == 400


def test_404():
    response = requests.get(
        BASE_URL.replace("/domain/ranking", "/domain/rank"),
        headers={"Authorization": TOKEN}
    )
    assert response.status_code == 404

# bonus tests
def test_invalid_token():
    response = requests.get(
        BASE_URL + "/google.com",
        headers={"Authorization": "invalid_token"}
    )
    assert response.status_code != 200

def test_multiple_requests():
    for i in range(10):
        response = requests.get(
            BASE_URL + "/google.com",
            headers={"Authorization": TOKEN}
        )
        assert response.status_code == 200			


	





