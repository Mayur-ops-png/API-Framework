import json
import os
import platform

import pytest

from api_client import ApiClient
from config import BASE_URL, USERNAME, PASSWORD, TIMEOUT


@pytest.fixture(scope="session")
def client():
    return ApiClient()

@pytest.fixture(scope="session")
def token(client):
    payload={"username":USERNAME,"password":PASSWORD}
    response=client.post("/auth/login",json=payload)
    assert response.status_code == 200
    return response.json()["accessToken"]

@pytest.fixture(scope="session", autouse=True)
def allure_environment(request):
    yield

    results_dir=request.config.getoption("--alluredir")
    if results_dir:
        with open(os.path.join(results_dir,"environment.properties"),"w") as file:
            file.write(f"Base_URL={BASE_URL}\n")
            file.write("Environment=QA\n")
            file.write("Tester=Mayur\n")
            file.write(f"Python={platform.python_version()}\n")
            file.write(f"OS={platform.system()} {platform.release()}\n")
            file.write(f"Timeout={TIMEOUT} seconds\n")

        categories=[
            {"name":"Product defects (assertion failed)","matchedStatuses":["failed"]},
            {"name":"Test defects (error in test code)","matchedStatuses":["broken"]},
            {"name":"Skipped tests","matchedStatuses":["skipped"]},
        ]
        with open(os.path.join(results_dir,"categories.json"),"w") as file:
            json.dump(categories,file)

        executor={"name":"Local run","type":"local","buildName":"API Framework"}
        with open(os.path.join(results_dir,"executor.json"),"w") as file:
            json.dump(executor,file)
