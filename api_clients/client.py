import requests

from config import BASE_URL, HEADERS

class APIClient:
    def get_all_posts(self):
        response = requests.get(f"{BASE_URL}/posts", headers=HEADERS)
        return response

    def get_post_id(self,post_id):
        response = requests.get(f"{BASE_URL}/posts/{post_id}", headers=HEADERS)
        return response

    def create_post(self,data):
        response = requests.post(f"{BASE_URL}/posts",headers=HEADERS, json=data)
        return response

    def update_post(self,post_id, data):
        response = requests.put(f"{BASE_URL}/posts/{post_id}",headers=HEADERS,json=data)
        return response

    def delete_post(self,post_id):
        response =  requests.delete(f"{BASE_URL}/posts/{post_id}", headers=HEADERS)
        return response





