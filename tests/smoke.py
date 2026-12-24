import pathlib, tempfile
from playwright.sync_api import sync_playwright

url = (pathlib.Path(__file__).resolve().parent.parent / 'app/index.html').as_uri()
with sync_playwright() as w:
    browser = w.chromium.launch()
    def page():
        g = browser.new_context(viewport={'width': 1440, 'height': 900}).new_page()
        g.errors = []
        g.on('pageerror', lambda e: g.errors.append(str(e)))
        g.on('dialog', lambda d: d.accept())
        g.goto(url); g.wait_for_timeout(500)
        return g
    accent = "getComputedStyle(document.documentElement).getPropertyValue('--a')"
    a = page(); a.click('[data-t="Aparência"]'); a.click('[data-th="use:Nord"]')
    a.fill('[data-tk=a]', '#ff8800'); assert a.evaluate(accent) == '#ff8800'
    out = pathlib.Path(tempfile.mkdtemp())
    for button, name in (('expt', 't.ostheme'), ('expl', 'l.oslayout')):
        with a.expect_download() as d: a.click(f'[data-th={button}]')
        d.value.save_as(out / name)
    b = page(); b.click('[data-t="Aparência"]')
    b.set_input_files('.pk[accept=".ostheme"]', out / 't.ostheme'); b.wait_for_timeout(500)
    assert b.evaluate(accent) == '#ff8800'
    b.set_input_files('.pk[accept=".oslayout"]', out / 'l.oslayout'); b.wait_for_timeout(500)
    b.reload(); b.wait_for_timeout(500); assert b.evaluate(accent) == '#ff8800'
    for tab in ('Mania', 'Design', 'Skin.ini', 'Interface'): b.click(f'[data-t="{tab}"]')
    assert not a.errors + b.errors, a.errors + b.errors
    print('ok')
