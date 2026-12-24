#!/usr/bin/env python3
"""Headless Playwright Desktop (1280x720) & Mobile (390x844) smoke test for web-build/."""
import hashlib
import os
import subprocess
import sys
import time
from playwright.sync_api import sync_playwright

WEB_DIR = "/workspace/projects/holo-xmas-vn/web-build"
QA_DIR = "/workspace/projects/holo-xmas-vn/qa"
PORT = 18802
URL = f"http://127.0.0.1:{PORT}/index.html"

os.makedirs(QA_DIR, exist_ok=True)

def wait_for_renpy_boot(page, timeout_s=45):
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        state = page.evaluate("""() => {
            const c = document.getElementById('canvas');
            const p = document.getElementById('presplash');
            const s = document.getElementById('statusDiv');
            const isGone = (el) => {
                if (!el) return true;
                const cs = getComputedStyle(el);
                return cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0 || el.classList.contains('hidden');
            };
            const rect = c ? c.getBoundingClientRect() : null;
            const st = s ? s.innerText.trim() : '';
            return { hasCanvas: !!c, w: rect ? rect.width : 0, h: rect ? rect.height : 0, pGone: isGone(p), sGone: isGone(s), statusText: st };
        }""")
        if state["hasCanvas"] and state["w"] > 100 and state["pGone"] and state["sGone"]:
            time.sleep(2.0)
            return state
        time.sleep(0.4)
    raise RuntimeError(f"Ren'Py Web did not finish booting within {timeout_s}s; last state={state}")

def click_game_coord(page, gx, gy, touch=False):
    # Compute 16:9 fitted game rect inside #canvas
    rect = page.evaluate("() => { const r = document.getElementById('canvas').getBoundingClientRect(); return {x:r.x, y:r.y, w:r.width, h:r.height}; }")
    cw, ch = rect["w"], rect["h"]
    target_aspect = 1280.0 / 720.0
    if cw / ch > target_aspect:
        gh = ch
        gw = ch * target_aspect
    else:
        gw = cw
        gh = cw / target_aspect
    ox = rect["x"] + (cw - gw) / 2.0
    oy = rect["y"] + (ch - gh) / 2.0
    px = ox + gw * (gx / 1280.0)
    py = oy + gh * (gy / 720.0)
    if touch:
        page.touchscreen.tap(px, py)
    else:
        page.mouse.click(px, py)

def canvas_hash(page):
    buf = page.locator("#canvas").screenshot()
    return hashlib.sha256(buf).hexdigest()[:16]

srv = subprocess.Popen(
    [sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1", "--directory", WEB_DIR],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
time.sleep(0.6)

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            executable_path="/usr/bin/google-chrome",
            args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"],
        )

        # --- DESKTOP 1280x720 ---
        d_errors = []
        d_ctx = browser.new_context(viewport={"width": 1280, "height": 720})
        d_page = d_ctx.new_page()
        d_page.on("pageerror", lambda e: d_errors.append(f"pageerror: {e}"))
        d_page.on("console", lambda m: d_errors.append(f"console.error: {m.text}") if m.type == "error" else None)

        d_page.goto(URL, wait_until="domcontentloaded", timeout=30000)
        d_boot = wait_for_renpy_boot(d_page)
        h_title = canvas_hash(d_page)
        d_page.screenshot(path=os.path.join(QA_DIR, "desktop-title.png"))

        # Click "Start New Winter" (x=220, y=360)
        click_game_coord(d_page, 220, 360, touch=False)
        time.sleep(2.0)

        # Advance to Holo's first sprite + dialogue
        for _ in range(19):
            click_game_coord(d_page, 640, 300, touch=False)
            time.sleep(0.45)
        time.sleep(0.8)

        h_before = canvas_hash(d_page)
        d_page.screenshot(path=os.path.join(QA_DIR, "desktop-gameplay.png"))

        click_game_coord(d_page, 640, 300, touch=False)
        time.sleep(0.7)
        h_after = canvas_hash(d_page)
        d_ctx.close()
        print(f"DESKTOP OK: boot={d_boot['w']:.0f}x{d_boot['h']:.0f}, title!=gameplay={h_title != h_before}, advance_changed={h_before != h_after}, errors={len(d_errors)}")
        if d_errors:
            print("DESKTOP ERRORS:", d_errors)

        # --- MOBILE 390x844 (touch/small) ---
        m_errors = []
        m_ctx = browser.new_context(
            viewport={"width": 390, "height": 844},
            has_touch=True,
            is_mobile=True,
            device_scale_factor=2,
        )
        m_page = m_ctx.new_page()
        m_page.on("pageerror", lambda e: m_errors.append(f"pageerror: {e}"))
        m_page.on("console", lambda m: m_errors.append(f"console.error: {m.text}") if m.type == "error" else None)

        m_page.goto(URL, wait_until="domcontentloaded", timeout=30000)
        m_boot = wait_for_renpy_boot(m_page)
        mh_title = canvas_hash(m_page)

        # Tap "Start New Winter"
        click_game_coord(m_page, 220, 365, touch=True)
        time.sleep(2.0)

        for _ in range(19):
            click_game_coord(m_page, 640, 300, touch=True)
            time.sleep(0.45)
        time.sleep(0.8)

        mh_before = canvas_hash(m_page)
        m_page.screenshot(path=os.path.join(QA_DIR, "mobile-gameplay.png"))

        click_game_coord(m_page, 640, 300, touch=True)
        time.sleep(0.7)
        mh_after = canvas_hash(m_page)
        m_ctx.close()
        browser.close()
        print(f"MOBILE OK: boot={m_boot['w']:.0f}x{m_boot['h']:.0f}, title!=gameplay={mh_title != mh_before}, advance_changed={mh_before != mh_after}, errors={len(m_errors)}")
        if m_errors:
            print("MOBILE ERRORS:", m_errors)
finally:
    srv.terminate()
    srv.wait(timeout=5)
    print("Temp HTTP server stopped cleanly.")
