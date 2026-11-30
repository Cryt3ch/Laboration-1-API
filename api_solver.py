import requests

BASE_URL = "http://10.3.10.104:3000"


def hamta_api_information():
    try:
        response = requests.get(
            f"{BASE_URL}/openapi.json",
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        print("Anslutningen till skolans API fungerar!")

        for path in data.get("paths", {}):
            print(path)

    except requests.exceptions.RequestException as error:
        print("Kunde inte ansluta till skolans API.")
        print(error)

    except ValueError:
        print("Servern skickade inte giltig JSON.")


if __name__ == "__main__":
    hamta_api_information()