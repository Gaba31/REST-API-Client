from client import APIClient
from exceptions import ResourceNotFoundError,ServerError,UnauthorizedError,BadRequestError,ApiClientError
from requests.exceptions import ConnectionError

client = APIClient()
def validate_post_data(title: str, body: str):
    if not title or not title.strip():
        return False, 'Title Cannot be Empty'

    if not body or not body.strip():
        return False, 'Body cannot be Empty'

    return True, None

def fetch_all_posts():
    try:
        response =  client.get_all_posts()
    except (ResourceNotFoundError,ServerError,UnauthorizedError,BadRequestError,ApiClientError) as e:
        print(f"Error: {e}")
    except ConnectionError as e:
        print(f"Unable to connect to Network: {e}")
    else:
        return response


def fetch_posts_by_id(post_id : str):
    try:
        response =  client.get_post_id(post_id)
    except (ResourceNotFoundError,ServerError,UnauthorizedError,BadRequestError,ApiClientError) as e:
        print(f"Error: {e}")
    except ConnectionError as e:
        print(f"Unable to connect to Network: {e}")
    else:
        return response


def create_post(title: str, body: str):
    is_valid, error = validate_post_data(title, body)
    if not is_valid:
        return {'error': error}

    payload = {
        'title': title,
        'body': body,
        'userId': 1
    }
    try:
        response = client.create_post(payload)
    except (ResourceNotFoundError,ServerError,UnauthorizedError,BadRequestError,ApiClientError) as e:
        print(f"Error: {e}")
    except ConnectionError as e:
        print(f"Unable to connect to Network: {e}")
    else:
        return response


def update_post(post_id: int, title : str, body : str):
    is_valid, error = validate_post_data(title, body)
    if not is_valid:
        return {"error": error}

    payload = {
        "title": title,
        "body": body,
        "userId": 1
    }
    try:
        response = client.update_post(post_id, payload)
    except (ResourceNotFoundError,ServerError,UnauthorizedError,BadRequestError,ApiClientError) as e:
        print(f"Error: {e}")
    except ConnectionError as e:
        print(f"Unable to connect to Network: {e}")
    else:
        return response

def delete_post(post_id : int):
    try:
        response = client.delete_post(post_id)
    except (ResourceNotFoundError,ServerError,UnauthorizedError,BadRequestError,ApiClientError) as e:
        print(f"Error: {e}")
    except ConnectionError as e:
        print(f"Unable to connect to Network: {e}")
    else:
        return True

