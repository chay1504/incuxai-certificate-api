# IncuXai Certificate Generator

Self-hosted Bannerbear replacement for certificate generation.

## Quick Start

```bash
pip install -r requirements.txt
playwright install chromium
python main.py
```

Server runs on `http://localhost:8000`

## API Endpoint

```
POST /generate-certificate
Content-Type: application/json

{
    "student_name": "John Anderson"
}

Returns: PNG image file
```

## Deploy to Google Cloud Run

```bash
# Build and push
gcloud builds submit --tag gcr.io/YOUR_PROJECT/certificate-api

# Deploy
gcloud run deploy certificate-api \
    --image gcr.io/YOUR_PROJECT/certificate-api \
    --platform managed \
    --allow-unauthenticated \
    --memory 1Gi
```

## Deploy to Railway

1. Push code to GitHub
2. Go to railway.app → New Project → Deploy from GitHub
3. Railway auto-detects Dockerfile and deploys

## Make.com Integration

1. Add **HTTP** module → **Make a request**
2. Configure:
   - **URL**: `https://your-deployed-url.com/generate-certificate`
   - **Method**: POST
   - **Body type**: JSON
   - **Request content**:
     ```json
     {
         "student_name": "{{student_name_from_previous_module}}"
     }
     ```
3. The response will be a PNG file you can save to Google Drive, send via email, etc.
