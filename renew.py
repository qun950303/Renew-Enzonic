import os, asyncio
from playwright.async_api import async_playwright
async def main():
    email=os.environ["EMAIL"]; pwd=os.environ["PASSWORD"]
    async with async_playwright() as p:
        b=await p.chromium.launch(headless=True)
        pg=await b.new_page()
        pg.set_default_timeout(60000)
        await pg.goto("https://panel.enzonic.com/login", wait_until="domcontentloaded", timeout=60000)
        await pg.wait_for_timeout(3000)
        if await pg.locator('input[type="email"], input[name="email"]').count():
            await pg.locator('input[type="email"], input[name="email"]').first.fill(email)
            await pg.locator('input[type="password"]').first.fill(pwd)
            await pg.locator('button[type="submit"]').first.click()
            await pg.wait_for_timeout(5000)
        await pg.goto("https://panel.enzonic.com/s/06b193ca", wait_until="domcontentloaded", timeout=60000)
        await pg.wait_for_timeout(5000)
        for text in ["保持唤醒","Keep online","Keep Online"]:
            loc=pg.get_by_text(text, exact=False)
            if await loc.count():
                await loc.first.click(); print("clicked",text); break
        else:
            print("button not found, try start")
            for text in ["启动","Start"]:
                loc=pg.get_by_text(text, exact=False)
                if await loc.count():
                    await loc.first.click(); print("started"); break
        await pg.wait_for_timeout(2000)
        await b.close()
asyncio.run(main())
