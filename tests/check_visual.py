"""Optional offline browser smoke test using the built-in lesson."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as folder, sync_playwright() as pw:
    tmp = Path(folder)
    browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.set_default_timeout(4000)
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto((root / "guide.html").as_uri())
    toggle = page.locator('[data-do="bad"]')
    for label in ("after", "before"):
        box = page.locator("#mock").bounding_box()
        page.screenshot(path=tmp / (label + ".png"), clip=dict(box, height=510))
        toggle.click()
    page.locator('[data-do="list"]').click()
    expect(page.locator("#mock")).to_contain_text("지출 내역")
    row = dict(title="여행 예산 · 첫인상 실습", device="학습서 웹", size="1280 × 900 CSS px",
               state="지출 기록 있음", status="통과", base="개선 전 예시", capture="개선 후 예시",
               head="개선 후 예시", before="before.png", after="after.png",
               problem="세 금액의 크기가 같고 ‘확인’을 누르면 어디로 갈지 알기 어려워요.",
               change="남은 예산을 크게 보여 주고 버튼에 ‘지출 내역 보기’라고 썼어요.",
               term="시각적 위계는 무엇을 먼저 읽게 할지 정하는 방법이에요. ‘잔액을 가장 크게, 계산 근거는 그 아래에 보여 줘’라고 요청해 보세요.",
               evidence="학습서의 예시 버튼을 눌러 지출 내역이 열리는지 확인했어요.", code="guide.html")
    other = dict(row, device="태블릿", status="미실행", evidence="실습용 미확인 사례")
    del other["before"], other["after"]
    source, output = tmp / "cases.json", tmp / "demo.html"
    source.write_text(json.dumps([row, other]), encoding="utf-8")
    subprocess.run([sys.executable, str(root / "examples/compare.py"), source, output], check=True)
    page.goto(output.as_uri())
    for width in (320, 390, 768, 1280):
        page.set_viewport_size({"width": width, "height": 850})
        for mode in ("side", "single", "over"):
            page.locator("#" + mode).click()
            if mode == "over":
                expect(page.locator("#range")).to_be_visible()
                page.locator("#range").press("ArrowRight")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator("#next").click()
    expect(page.locator("#modes")).to_be_hidden()
    page.locator("select").first.select_option(label="학습서 웹")
    expect(page.locator("#position")).to_have_text("1 / 1")
    page.locator("select").nth(3).select_option(label="미실행")
    expect(page.locator("#card")).to_be_hidden()
    assert not errors, errors
    browser.close()
