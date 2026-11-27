# DukaLens AI — Google Cloud Run Deployment Guide

## 0. Live Deployment
- **Service Name:** `dukalens-ai`
- **Region:** `us-central1`
- **Project:** `gdg-pwani`
- **Live URL:** [https://dukalens-ai-495517171742.us-central1.run.app](https://dukalens-ai-495517171742.us-central1.run.app)
- **Status:** 🟢 Active, serving 100% of traffic

---

## 1. Prerequisites
- Google Cloud account with access to an active Google Cloud Project (e.g. hackathon project).
- Google Cloud CLI (`gcloud`) installed and authenticated:
  ```bash
  gcloud auth login
  gcloud config set project YOUR_PROJECT_ID
  ```
- Artifact Registry and Cloud Run APIs enabled:
  ```bash
  gcloud services enable run.googleapis.com artifactregistry.googleapis.com
  ```

---

## 2. Option A: Source-Based Cloud Run Deployment (Recommended)

Google Cloud Run allows direct source-to-service deployment without manually building containers:

```bash
gcloud run deploy dukalens-ai \
    --source . \
    --region us-central1 \
    --platform managed \
    --allow-unauthenticated \
    --port 8080 \
    --memory 1Gi \
    --cpu 1 \
    --min-instances 0 \
    --max-instances 3 \
    --set-env-vars GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE
```

---

## 3. Option B: Docker Containerized Deployment

### 1. Build and Test Locally
```bash
docker build -t dukalens-ai .
docker run -p 8080:8080 -e GEMINI_API_KEY=your_key dukalens-ai
```
Visit `http://localhost:8080` to verify.

### 2. Push to Google Artifact Registry
```bash
# Configure Docker auth
gcloud auth configure-docker us-central1-docker.pkg.dev

# Create repository if not already created
gcloud artifacts repositories create dukalens-repo \
    --repository-format=docker \
    --location=us-central1 \
    --description="DukaLens AI Container Repository"

# Tag and push image
docker tag dukalens-ai us-central1-docker.pkg.dev/YOUR_PROJECT_ID/dukalens-repo/dukalens-ai:v1
docker push us-central1-docker.pkg.dev/YOUR_PROJECT_ID/dukalens-repo/dukalens-ai:v1

# Deploy image to Cloud Run
gcloud run deploy dukalens-ai \
    --image us-central1-docker.pkg.dev/YOUR_PROJECT_ID/dukalens-repo/dukalens-ai:v1 \
    --region us-central1 \
    --platform managed \
    --allow-unauthenticated \
    --port 8080 \
    --memory 1Gi \
    --max-instances 3
```

---

## 4. Verification Checklist
- [x] Application listens on `0.0.0.0` and uses the `$PORT` environment variable.
- [x] Streamlit runs in headless mode (`--server.headless=true`).
- [x] Session data resets cleanly per user without cross-contamination.
- [x] AI agent falls back gracefully if API quotas or credentials are not configured.
- [x] Health check passes at the root URL `/`.
