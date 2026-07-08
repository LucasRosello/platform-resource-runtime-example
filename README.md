# Platform Resource Runtime Example

Minimal Python app that uses `platform-resource-runtime` to read a
platform-managed Secrets Manager secret, connect to the DynamoDB table described
by that secret, write one item and read it back.

## Demo Resource

This example works with the resource created by the demo flow:

```text
Secret name: secrets-broker-api-dev-secret-metadata-smoke
Table name:  secrets-broker-api-dev-secret-metadata-smoke
Region:      us-east-1
```

## Run Locally

Install from GitHub:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
$env:AWS_REGION = "us-east-1"
$env:PLATFORM_RESOURCE_SECRET_NAME = "secrets-broker-api-dev-secret-metadata-smoke"
.\.venv\Scripts\python app.py
```

During local development next to the library repo:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-local.txt
$env:AWS_REGION = "us-east-1"
$env:PLATFORM_RESOURCE_SECRET_NAME = "secrets-broker-api-dev-secret-metadata-smoke"
.\.venv\Scripts\python app.py
```

On AWS compute, prefer IAM roles. Locally, AWS CLI credentials are enough.
