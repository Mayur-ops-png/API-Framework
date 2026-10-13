import allure
import pytest

from config import USERNAME,PASSWORD

pytestmark=allure.feature("Login Functionality")


@pytest.mark.smoke
@allure.story("Valid login")
@allure.severity(allure.severity_level.BLOCKER)
@allure.title("verify login functionality with valid user")
@allure.description("Logs in with a valid username and password and checks the status code.")
def test_login_functionality_with_valid_user(client):
    payload={"username":USERNAME,"password":PASSWORD}

    with allure.step("Send the login request"):
        response=client.post("/auth/login",json=payload)

    with allure.step("Verify the status code is 200"):
        data=response.json()
        print(data)
        assert response.status_code == 200


@pytest.mark.negative
@allure.story("Invalid login")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("verify login functionality with invalid user")
@allure.description("Logs in with a username that does not exist and checks the error.")
def test_login_functionality_with_invalid_user(client):
    payload={"username":"wronguser","password":PASSWORD}

    with allure.step("Send the login request with a wrong username"):
        response=client.post("/auth/login",json=payload)

    with allure.step("Verify the status code is 400 and the error message"):
        assert response.status_code == 400
        data=response.json()
        assert data["message"] == "Invalid credentials"
