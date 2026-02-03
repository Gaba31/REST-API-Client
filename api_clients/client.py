import requests
from config import BASE_URL, HEADERS
from exceptions import (
        ResourceNotFoundError,
        ServerError,
        UnauthorizedError,
        BadRequestError,
        ApiClientError

    )


class APIClient:

    @staticmethod
    def response_handler(response):
        if response.status_code in (200, 201):
            return response.json()

        elif response.status_code == 400:
            raise BadRequestError()

        elif response.status_code == 401:
            raise UnauthorizedError()

        elif response.status_code == 404:
            raise ResourceNotFoundError()

        elif response.status_code >= 500:
            raise ServerError()
        else:
            raise ApiClientError()





    def get_all_posts(self):
        response = requests.get(f"{BASE_URL}/posts", headers=HEADERS)
        return APIClient.response_handler(response)

    def get_post_id(self,post_id):
        response = requests.get(f"{BASE_URL}/posts/{post_id}", headers=HEADERS)
        return APIClient.response_handler(response)


    def create_post(self,data):
        response = requests.post(f"{BASE_URL}/posts",headers=HEADERS, json=data)
        return APIClient.response_handler(response)


    def update_post(self,post_id, data):
        response = requests.put(f"{BASE_URL}/posts/{post_id}",headers=HEADERS,json=data)
        return APIClient.response_handler(response)


    def delete_post(self,post_id):
        response =  requests.delete(f"{BASE_URL}/posts/{post_id}", headers=HEADERS)
        return APIClient.response_handler(response)






