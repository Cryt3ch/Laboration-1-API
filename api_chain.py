
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def hamta_api_kedja():
    try:
        with requests.Session() as session:
            # Steg 1: Hamta anvandaren
            response = session.get(
                f"{BASE_URL}/users/1",
                timeout=10
            )
            response.raise_for_status()

            user = response.json()
            user_id = user["id"]

            print("Steg 1 lyckades!")
            print("Anvandare:", user["name"])
            print("Anvandar-ID:", user_id)

            # Steg 2: Anvand ID fran steg 1
            response = session.get(
                f"{BASE_URL}/posts",
                params={"userId": user_id},
                timeout=10
            )
            response.raise_for_status()

            posts = response.json()

            if not isinstance(posts, list):
                raise ValueError("Forvantade en lista med inlagg")

            print("\nSteg 2 lyckades!")
            print("Antal inlagg:", len(posts))

            if posts:
                print("Forsta inlagget:", posts[0]["title"])

    except requests.exceptions.RequestException as error:
        print("HTTP-fel:", error)

    except (ValueError, KeyError, TypeError) as error:
        print("Fel i API-data:", error)


if __name__ == "__main__":
    hamta_api_kedja()
