import requests


BASE_URL = "https://example.invalid/members"
API_KEY = "YOUR_API_KEY"


def get_member(member_id):
    url = f"{BASE_URL}/{member_id}"
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("GET request failed:", error)
        return None


def create_member(member):
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.post(
            BASE_URL,
            json=member,
            headers=headers,
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("POST request failed:", error)
        return None


def replace_member(member_id, member):
    url = f"{BASE_URL}/{member_id}"
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.put(
            url,
            json=member,
            headers=headers,
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("PUT request failed:", error)
        return None


def update_member(member_id, changes):
    url = f"{BASE_URL}/{member_id}"
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.patch(
            url,
            json=changes,
            headers=headers,
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("PATCH request failed:", error)
        return None


def delete_member(member_id):
    url = f"{BASE_URL}/{member_id}"
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.delete(url, headers=headers, timeout=10)
        response.raise_for_status()
        return True
    except requests.RequestException as error:
        print("DELETE request failed:", error)
        return False


if __name__ == "__main__":
    print("Riverside Gym API functions prepared.")
    print("External requests are disabled.")