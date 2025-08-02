from fastapi import FastAPI, Request
from playwright.async_api import async_playwright
import asyncio

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Playwright scraper is ready!"}

@app.post("/scrape")
async def scrape_url(request: Request):
    data = await request.json()
    url = data.get("url")
    if not url:
        return {"error": "URL missing"}

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url)
        content = await page.content()
        await browser.close()
        return {"html": content[:500]}  # Limita para evitar tamaño excesivo