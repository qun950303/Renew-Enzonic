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
        await pg.locator('input[name="identifier"]').fill(email)
        await pg.locator('input[name="password"]').fill(pwd)
        await pg.get_by_role("button", name="Continue", exact=True).click()
        await pg.wait_for_timeout(5000)
        print("after login",pg.url)
        print((await pg.content())[:3000])
        for btn in await pg.locator('button').all():
            try: print("btn",await btn.inner_text())
            except: pass
        # client-trust page: click trust/continue
        for name in ["Trust","信任","Continue","继续","CONTINUE"]:
            loc=pg.get_by_role("button", name=name)
            if await loc.count():
                try:
                    await loc.first.click(timeout=5000); print("clicked trust",name); break
                except Exception as e: print(e)
        await pg.wait_for_timeout(8000)
        print("after trust",pg.url)
        await pg.goto("https://panel.enzonic.com/s/06b193ca", wait_until="domcontentloaded", timeout=60000)
        await pg.wait_for_timeout(8000)
        print("server",pg.url)
        for btn in await pg.locator('button').all():
            try: print("btn",await btn.inner_text())
            except: pass
        for text in ["保持唤醒","Keep online"]:
            loc=pg.get_by_text(text, exact=False)
            if await loc.count():
                await loc.first.click(); print("clicked",text); break
        else: print("button not found")
        await b.close()
asyncio.run(main())
