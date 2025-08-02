# ScraperGPTProPlusUltimateFix

Scrapes Facebook Ads Library data using FastAPI and Playwright.

## 🚀 How to Deploy on Render.com

1. Upload this repo to GitHub.
2. On Render.com, create a new Web Service with:
   - **Build Command**: `pip install -r requirements.txt && playwright install --with-deps`
   - **Start Command**: `uvicorn app:app --host 0.0.0.0 --port 10000`
   - **Python Version**: 3.11.9

## 🧪 Local Development

```bash
pip install -r requirements.txt
playwright install
uvicorn app:app --reload
```

## 📬 POST /scrape

**Body**
```json
{
  "url": "https://www.facebook.com/ads/library/?..."
}
```
Returns: Raw HTML content of the page.
