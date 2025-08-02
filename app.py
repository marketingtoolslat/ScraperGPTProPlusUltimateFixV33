from fastapi import FastAPI, Request
from playwright.async_api import async_playwright
import uvicorn

app = FastAPI()

@app.post("/scrape")
async def scrape_facebook(request: Request):
    data = await request.json()
    url = data.get("url")
    if not url:
        return {"error": "URL is required"}

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url, timeout=60000)
        content = await page.content()
        await browser.close()

    return {"html": content}

@app.get("/")
def read_root():
    return {"message": "Facebook Ads Scraper is running."}
