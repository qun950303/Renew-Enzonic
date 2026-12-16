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
        print("login url", pg.url, "title", await pg.title())
        print((await pg.content())[:2000])
        inputs=await pg.locator('input').all()
        for i in inputs:
            print("input", await i.get_attribute("type"), await i.get_attribute("name"), await i.get_attribute("placeholder"))
        if await pg.locator('input[type="email"], input[name="email"], input[type="text"]').count():
            await pg.locator('input[type="email"], input[name="email"], input[type="text"]').first.fill(email)
            await pg.locator('input[type="password"]').first.fill(pwd)
            btns=await pg.locator('button').all()
            for btn in btns: print("button", await btn.inner_text())
            await pg.locator('button[type="submit"], button:has-text("登录"), button:has-text("Login"), button:has-text("Sign in")').first.click()
            await pg.wait_for_timeout(8000)
        print("after login", pg.url)
        await pg.goto("https://panel.enzonic.com/s/06b193ca", wait_until="domcontentloaded", timeout=60000)
        await pg.wait_for_timeout(8000)
        print("server url", pg.url)
        btns=await pg.locator('button').all()
        for btn in btns:
            try: print("btn", await btn.inner_text())
            except: pass
        for text in ["保持唤醒","Keep online"]:
            loc=pg.get_by_text(text, exact=False)
            if await loc.count():
                await loc.first.click(); print("clicked",text); break
        await b.close()
asyncio.run(main())
