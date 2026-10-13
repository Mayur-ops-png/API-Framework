import allure
import requests
from config import BASE_URL ,TIMEOUT

class ApiClient:
    def get(self,path,params=None,headers=None):
        response=requests.get(BASE_URL + path,params=params,headers=headers,timeout=TIMEOUT)
        self._attach("GET",path,params,response)
        return response

    def post(self,path,json=None,headers=None):
        response=requests.post(BASE_URL + path,json=json,headers=headers,timeout=TIMEOUT)
        self._attach("POST",path,json,response)
        return response

    def put(self,path,json=None,headers=None):
        response=requests.put(BASE_URL + path,json=json,headers=headers,timeout=TIMEOUT)
        self._attach("PUT",path,json,response)
        return response

    def patch(self,path,json=None,headers=None):
        response=requests.patch(BASE_URL + path,json=json,headers=headers,timeout=TIMEOUT)
        self._attach("PATCH",path,json,response)
        return response

    def delete(self,path,headers=None):
        response=requests.delete(BASE_URL + path,headers=headers,timeout=TIMEOUT)
        self._attach("DELETE",path,None,response)
        return response

    def _attach(self,method,path,sent,response):
        if isinstance(sent,dict) and "password" in sent:
            sent={**sent,"password":"****"}

        authorization=response.request.headers.get("Authorization")
        if authorization:
            authorization="sent ({}...)".format(authorization[:20])
        else:
            authorization="not sent"

        with allure.step(f"{method} {path}"):
            allure.attach(f"{method} {BASE_URL + path}\n\n"
                          f"Authorization header: {authorization}\n"
                          f"Sent: {sent}",
                          name="Request",attachment_type=allure.attachment_type.TEXT)
            allure.attach(f"Status code: {response.status_code}\n"
                          f"Time: {response.elapsed.total_seconds()} seconds\n\n{response.text}",
                          name="Response",attachment_type=allure.attachment_type.TEXT)
