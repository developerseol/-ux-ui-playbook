"""Optional browser regression check. Run with Python Playwright and Chromium."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto((Path(__file__).resolve().parents[1] / "guide.html").as_uri())
    lessons = page.locator("#course button")
    for width in (320, 390, 1280):
        page.set_viewport_size({"width": width, "height": 860})
        lessons.nth(1).click()
        page.locator("#lgView" if width > 600 else "#smView").click()
        opener = page.locator('[data-do="open"]')
        opener.click()
        page.locator('[data-do="v60"]').click()
        first, last = page.locator('[data-do="v40"]'), page.locator('[data-do="cancel"]')
        last.focus()
        page.keyboard.press("Tab")
        expect(first).to_be_focused()
        page.keyboard.press("Shift+Tab")
        expect(last).to_be_focused()
        page.keyboard.press("Escape")
        expect(opener).to_be_focused()
        expect(page.locator("#mock .bill")).to_have_text("50만 원")
        lessons.nth(5).click()
        load = page.locator('[data-do="load"]')
        load.click()
        expect(load).to_have_text("다시 시도하기")
        expect(load).to_be_focused()
        load.click()
        expect(page.locator('[data-do="loaded"]')).to_be_focused()
        page.locator("#again").click()
        load.click()
        page.locator("#copyNow").focus()
        expect(load).to_have_text("다시 시도하기")
        expect(page.locator("#copyNow")).to_be_focused()
    assert not errors, errors
    browser.close()
