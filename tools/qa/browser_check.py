#!/usr/bin/env python3
"""Браузерная проверка страниц Belgrade Bespoke (Playwright, headless Chromium).

Поднимает локальный http.server в корне репозитория и для каждой страницы:
  - ошибки JS (pageerror) и console.error, неудачные запросы к своему хосту;
  - один h1, title, canonical, JSON-LD парсится (после выполнения JS);
  - если есть переключатель языков: клик EN -> текст h1 меняется, RU -> возвращается;
  - мобильная ширина 375px: нет горизонтальной прокрутки; скриншоты desktop/mobile.

Запуск:  python3 tools/qa/browser_check.py [--out DIR] [страницы...]
По умолчанию проверяется главная /.
Код возврата 1, если есть ошибки (FAIL). Внешние ресурсы (GTM, карты, CDN) не считаются ошибкой сайта.
"""
import argparse, json, os, socket, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PAGES = ["/"]


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages", nargs="*")
    ap.add_argument("--out", default=os.path.join(os.environ.get("TMPDIR", "/tmp"), "belgrade-qa"))
    a = ap.parse_args()
    pages = [p for p in (a.pages or DEFAULT_PAGES) if (ROOT / p.lstrip("/")).exists() or p.endswith("/")]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    port = free_port(); base = f"http://127.0.0.1:{port}"
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    fails = 0
    try:
        time.sleep(1)
        with sync_playwright() as p:
            br = p.chromium.launch(headless=True)
            for path in pages:
                res = {"page": path, "errors": [], "warnings": []}
                ctx = br.new_context(viewport={"width": 1280, "height": 900})
                pg = ctx.new_page()
                pg.on("pageerror", lambda e, r=res: r["errors"].append(f"JS: {e}"))
                pg.on("console", lambda m, r=res: m.type == "error" and r["warnings"].append(f"console: {m.text[:160]}"))
                pg.on("response", lambda resp, r=res: (resp.url.startswith(base) and resp.status >= 400)
                      and r["errors"].append(f"HTTP {resp.status} {resp.url[len(base):]}"))
                try:
                    pg.goto(base + path, wait_until="networkidle", timeout=30000)
                except Exception as e:
                    pg.goto(base + path, wait_until="load", timeout=30000)
                    res["warnings"].append(f"networkidle не дождались: {str(e)[:80]}")
                h1 = pg.locator("h1")
                if h1.count() != 1: res["errors"].append(f"h1: {h1.count()}")
                if not pg.title(): res["errors"].append("нет title")
                if pg.locator('link[rel="canonical"]').count() != 1:
                    res["warnings"].append(f"canonical: {pg.locator('link[rel=canonical]').count()}")
                for i, b in enumerate(pg.locator('script[type="application/ld+json"]').all_text_contents()):
                    try: json.loads(b)
                    except Exception as e: res["errors"].append(f"JSON-LD #{i}: {e}")
                if pg.locator("#lang-en").count() and h1.count():
                    ru = h1.first.inner_text().strip()
                    pg.click("#lang-en"); pg.wait_for_timeout(400)
                    en = h1.first.inner_text().strip()
                    pg.click("#lang-ru"); pg.wait_for_timeout(400)
                    back = h1.first.inner_text().strip()
                    if en == ru: res["warnings"].append("EN: текст h1 не поменялся")
                    if back != ru: res["errors"].append("RU после EN не вернулся")
                    res["lang"] = {"ru": ru[:60], "en": en[:60]}
                slug = path.strip("/").replace("/", "_") or "index"
                pg.screenshot(path=str(out / f"{slug}-desktop.png"), full_page=False)
                pg.set_viewport_size({"width": 375, "height": 800}); pg.wait_for_timeout(300)
                sw = pg.evaluate("document.documentElement.scrollWidth")
                if sw > 380: res["warnings"].append(f"mobile: горизонтальная прокрутка, ширина {sw}px")
                pg.screenshot(path=str(out / f"{slug}-mobile.png"), full_page=False)
                ctx.close()
                status = "FAIL" if res["errors"] else ("WARN" if res["warnings"] else "OK")
                fails += status == "FAIL"
                print(f"[{status}] {path}")
                for e in res["errors"]: print("   ✗", e)
                for w in res["warnings"]: print("   !", w)
                if "lang" in res: print(f"   RU/EN: «{res['lang']['ru']}» / «{res['lang']['en']}»")
            br.close()
    finally:
        srv.terminate()
    print(f"\nСкриншоты: {out}")
    print("ИТОГ:", "FAIL" if fails else "OK", f"({fails} страниц с ошибками)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
