# Laboration 1 – Flerstegs-API

Pythonprojekt för kursen **Programmering för penetrationstestare**.

## Syfte

Projektet tränar HTTP-anrop med Python och `requests`, JSON-hantering, kommandoradsargument, felhantering och automatisering av flera beroende API-anrop.

Målet med skolans ursprungliga laboration är att lösa en API-kedja via Tailscale och hämta en flagga (`FLAG{xxxxx}`). Skolans CTF-API är inte tillgängligt på den tidigare angivna adressen; därför innehåller projektet tills vidare en generell HTTP-klient och en fungerande övningskedja mot ett offentligt test-API.

## Tekniker

- Python 3.13 och `requests`
- REST/HTTP (GET och POST) och JSON
- `argparse` för kommandoradsargument
- `try/except`, timeout och kontroll av HTTP-status
- Git och GitHub
- Tailscale för den framtida skolmiljön

## Installation (Windows PowerShell)

Klona projektet och gå till projektmappen, eller öppna din befintliga projektmapp.

Skapa en virtuell miljö:

```powershell
py -3.13 -m venv .venv
```

Installera beroenden:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Användning

### 1. Generell HTTP-klient – `http_client.py`

GET: hämta ett JSON-svar från ett test-API:

```powershell
.\.venv\Scripts\python.exe .\http_client.py --url https://jsonplaceholder.typicode.com/users/1
```

POST: skicka JSON från den medföljande testfilen:

```powershell
.\.venv\Scripts\python.exe .\http_client.py --url https://jsonplaceholder.typicode.com/posts --method POST --json-file .\test_payload.json
```

Klienten har också argumentet `--timeout` (standard: 10 sekunder). Använd `--help` för att se alla alternativ:

```powershell
.\.venv\Scripts\python.exe .\http_client.py --help
```

### 2. Beroende API-anrop – `api_chain.py`

Programmet hämtar först användare 1 och använder sedan användarens ID för att hämta den användarens inlägg:

```powershell
.\.venv\Scripts\python.exe .\api_chain.py
```

### 3. Skolans API – `api_solver.py`

Denna fil innehåller en första kontroll som försöker läsa API:ts OpenAPI-dokumentation från `/openapi.json`. Den har fortfarande den gamla IP-adressen hårdkodad. **Den är inte en färdig CTF-lösning** och behöver uppdateras efter att Marcus meddelat aktuell serveradress.

## Genomförda manuella tester

| Kontroll | Resultat |
| --- | --- |
| GET mot JSONPlaceholder | HTTP 200 och JSON-svar |
| POST mot JSONPlaceholder | HTTP 201 och simulerat svar |
| Två beroende GET-anrop | Användar-ID 1 och 10 inlägg |
| Timeout `0` | Avvisas av `argparse` |
| Saknad JSON-fil | Tydligt felmeddelande från `argparse` |

JSONPlaceholder är ett publikt test-API. POST-anropen simulerar skapade resurser och sparar inte data permanent.

## Automatiserade tester

Projektet innehåller enhetstester med Pythons inbyggda `unittest` i `test_http_client.py` och `test_exit_codes.py`.

Kör samtliga tester från projektmappen:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -v
```

De åtta godkända testerna kontrollerar:

- Giltiga och ogiltiga URL:er
- Att andra protokoll än HTTP/HTTPS avvisas
- GET med simulerat HTTP 200-svar
- POST med simulerat HTTP 201-svar
- Hantering av simulerad timeout
- Returvärde `0` för lyckat HTTP 200-anrop
- Returvärde `1` för misslyckat HTTP 404-anrop

GET-, POST- och timeout-testerna använder mockade svar och kräver därför ingen kontakt med en extern API-server.

## Status och fortsatt arbete

- **Klart:** Generell HTTP-klient, GET/POST med JSON, tvåstegs-exempel, grundläggande felhantering, korrekta exit-koder och åtta godkända automatiserade tester.
- **Återstår:** Utökad testtäckning samt anpassning till skolans faktiska CTF-steg och kortlivade token när API-miljön är tillgänglig.
- **Inlämning:** Projektet är under utveckling och den ursprungliga CTF-flaggan har ännu inte hämtats.

Använd endast klienten mot API:er som du har tillstånd att testa.
