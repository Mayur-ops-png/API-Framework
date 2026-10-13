import allure
import pytest

from common_functions import get_auth_headers

pytestmark = allure.feature("Authentication")


@pytest.mark.smoke
@allure.story("Token")
@allure.severity(allure.severity_level.BLOCKER)
@allure.title("Login returns a token")
@allure.description("Logs in with a valid user and checks that an access token is returned.")
def test_login_return_token(token):
    assert token is not None


@allure.story("Profile")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Profile is returned with a valid token")
@allure.description("Calls the profile API with a valid token and checks the user details.")
def test_get_access_with_token(client,token):
    with allure.step("Get the headers with the token"):
        headers=get_auth_headers(token)

    with allure.step("Call the profile API and pass the headers"):
        response=client.get("/auth/me",headers=headers)

    with allure.step("Verify the status code and the username"):
        assert response.status_code == 200
        assert response.json()["username"] == "emilys"


@pytest.mark.negative
@allure.story("Profile")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Profile returns 401 without a token")
@allure.description("Calls the profile API without a token and checks that access is refused.")
def test_get_profile_without_token(client):
    with allure.step("Call the profile API without a token"):
        response=client.get("/auth/me")

    with allure.step("Verify the status code is 401"):
        assert response.status_code == 401
