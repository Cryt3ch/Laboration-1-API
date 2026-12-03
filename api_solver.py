
import argparse
import requests
from http_client import valid_url


def hamta_api_information(base_url):
    url = f"{base_url.rstrip('/')}/openapi.json"

    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=False
        )
        response.raise_for_status()

        if not 200 <= response.status_code < 300:
            print(f"Oväntad HTTP-status: {response.status_code}")
            return 1

        data = response.json()
        paths = data.get("paths")

        if not isinstance(paths, dict):
            print("API-dokumentationen saknar giltiga endpoints.")
            return 1

        print("API-dokumentation hämtad!")
        print("Tillgängliga endpoints:")

        for path, methods in paths.items():
            for method in methods:
                if method.lower() in (
                    "get", "post", "put", "patch", "delete"
                ):
                    print(f"{method.upper()} {path}")

        return 0

    except requests.exceptions.RequestException as error:
        print(f"Kunde inte hämta API-dokumentationen: {error}")
    except (ValueError, AttributeError) as error:
        print(f"Ogiltig API-dokumentation: {error}")

    return 1


def main():
    parser = argparse.ArgumentParser(
        description="Hämta endpoints från ett OpenAPI"
    )
    parser.add_argument(
        "--base-url",
        required=True,
        help="API-serverns grundadress"
    )

    args = parser.parse_args()

    if not valid_url(args.base_url):
        parser.error("Ange en giltig HTTP- eller HTTPS-adress.")

    return hamta_api_information(args.base_url)


if __name__ == "__main__":
    raise SystemExit(main())
