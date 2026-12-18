import os
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import expect, sync_playwright


class SiteHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def check_playgrounds(url):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path=os.environ.get("CHROMIUM_EXECUTABLE")
        )
        page = browser.new_page()
        page.set_default_timeout(60_000)
        expect.set_options(timeout=60_000)

        for chapter, selector, text in [
            ("02-text-to-tree", ".lazy-tree-node", "double"),
            ("03-who-is-who", ".lazy-name", "double"),
            ("04-what-is-what", ".lazy-inferred", "double ::"),
        ]:
            page.goto(f"{url}/{chapter}/")
            playground = page.locator(".lazy-play")
            playground.scroll_into_view_if_needed()
            expect(playground.locator(selector).filter(has_text=text).first).to_be_visible()

        page.goto(f"{url}/05-the-honest-language/")
        editor = page.get_by_role("textbox", name="Haskell expression")
        editor.scroll_into_view_if_needed()
        fc = page.get_by_label("System FC expression")
        expect(fc).to_contain_text("case ")
        editor.fill("id True")
        expect(fc).to_contain_text("@tBool")
        editor.fill("if () then True else False")
        expect(page.locator(".lazy-problems")).to_contain_text("Bool")
        expect(fc).to_have_count(0)

        page.goto(f"{url}/01-machine-code/")
        playground = page.locator(".lazy-play")
        playground.get_by_role(
            "button", name=re.compile("^Enable the compiler in this browser")
        ).click()
        playground.get_by_role("button", name="Run", exact=True).click()
        expect(page.get_by_label("Program output")).to_contain_text(
            "Hello, compiler!", timeout=180_000
        )
        browser.close()


if __name__ == "__main__":
    with ThreadingHTTPServer(
        ("127.0.0.1", 0), partial(SiteHandler, directory="site")
    ) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            check_playgrounds(f"http://127.0.0.1:{server.server_port}")
        finally:
            server.shutdown()
