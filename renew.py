import os, asyncio
from playwright.async_api import async_playwright
async def main():
    email=os.environ.get("EMAIL") or os.environ.get("ENZONIC_USER")
    pwd=os.environ.get("PASSWORD") or os.environ.get("ENZONIC_PASS")
    async with async_playwright() as p:
        b=await p.chromium.launch(headless=True)
        pg=await b.new_page()
        pg.set_default_timeout(60000)
        await pg.goto("https://panel.enzonic.com/login", wait_until="domcontentloaded", timeout=60000)
        await pg.wait_for_timeout(3000)
        print("login",pg.url)
        await pg.locator('input[name="identifier"]').fill(email)
        await pg.locator('input[name="password"]').fill(pwd)
        await pg.get_by_role("button", name="Continue", exact=True).click()
        await pg.wait_for_timeout(8000)
        print("after",pg.url)
        await pg.goto("https://panel.enzonic.com/s/06b193ca", wait_until="domcontentloaded", timeout=60000)
        await pg.wait_for_timeout(8000)
        print("server",pg.url)
        for btn in await pg.locator('button').all():
            try: print("btn",await btn.inner_text())
            except: pass
        clicked=False
        for text in ["保持唤醒","Keep online","Keep Online"]:
            loc=pg.get_by_text(text, exact=False)
            if await loc.count():
                await loc.first.click(); print("clicked",text); clicked=True; break
        if not clicked: print("button not found")
        await pg.wait_for_timeout(2000)
        await b.close()
asyncio.run(main())
