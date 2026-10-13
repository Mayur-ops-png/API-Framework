import allure
import pytest

from api_endpoints import PRODUCTS, PRODUCT_SEARCH

pytestmark = allure.feature("Products")


@pytest.mark.smoke
@allure.story("Pagination")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Limit returns the correct number of products")
@allure.description("Requests 5 products and checks that exactly 5 are returned.")
def test_limit_return_correct_number_of_list(client):
    with allure.step("Request products with limit 5"):
        response=client.get(PRODUCTS,params={"limit":5,"skip":0})

    with allure.step("Verify the status code and the number of products"):
        assert response.status_code == 200
        data=response.json()
        assert len(data["products"]) == 5
