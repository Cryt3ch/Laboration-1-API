
import argparse
import json
import requests
from urllib.parse import urlparse


def valid_url(url):
    parsed = urlparse(url)
    return (
        parsed.scheme in ("http", "https")
        and bool(parsed.netloc)
    )


def send_request(method, url, timeout, json_data=None):
    try:
        response = requests.request(
            method=method,
            url=url,
            json=json_data,
            timeout=timeout,
            allow_redirects=False
        )

        print(f"HTTP-status: {response.status_code}")
        response.raise_for_status()

        if 300 <= response.status_code < 400:
            print("Fel: API-servern skickade en omdirigering.")
            return 1

        try:
            data = response.json()
            print(json.dumps(data, indent=2, ensure_ascii=False))
        except ValueError:
            print("Svaret är inte JSON:")
            print(response.text[:1000])

        return 0

    except requests.exceptions.Timeout:
        print("Fel: API-servern svarade inte i tid.")

    except requests.exceptions.ConnectionError:
        print("Fel: Kunde inte ansluta till API-servern.")

    except requests.exceptions.HTTPError as error:
        print(f"HTTP-fel: {error}")

    except requests.exceptions.RequestException as error:
        print(f"API-fel: {error}")

    return 1


def main():
    parser = argparse.ArgumentParser(
        description="Generell HTTP API-klient"
    )

    parser.add_argument("--url", required=True)

    parser.add_argument(
        "--method",
        choices=["GET", "POST"],
        default="GET"
    )

    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--json-file")

    args = parser.parse_args()

    if not valid_url(args.url):
        parser.error("Ange en giltig HTTP- eller HTTPS-adress.")

    if args.timeout <= 0:
        parser.error("Timeout måste vara större än noll.")

    if args.json_file and args.method != "POST":
        parser.error("--json-file används bara med POST.")

    payload = None

    if args.json_file:
        try:
            with open(args.json_file, encoding="utf-8") as file:
                payload = json.load(file)
        except (OSError, ValueError) as error:
            parser.error(f"Kunde inte läsa JSON-filen: {error}")

    return send_request(
        args.method,
        args.url,
        args.timeout,
        payload
    )


if __name__ == "__main__":
    raise SystemExit(main())
