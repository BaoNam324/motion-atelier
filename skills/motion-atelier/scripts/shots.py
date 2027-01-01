#!/usr/bin/env python3
"""Screenshot a page so the agent can look at its own work (optional: needs Playwright)."""
import argparse, base64, json, sys
from pathlib import Path

VIEWS = (('desktop', 1280, 800, 'no-preference', ''), ('mobile', 390, 844, 'no-preference', ''),
         ('grey', 1280, 800, 'no-preference', 'html{filter:grayscale(1)}'), ('reduced', 1280, 800, 'reduce', ''))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('target', help='HTML file or http(s) URL')
    ap.add_argument('--out', default=Path('shots'), type=Path)
    args = ap.parse_args(argv)
    url = args.target if args.target.startswith(('http://', 'https://')) else Path(args.target).resolve().as_uri()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(json.dumps({'error': 'Install: pip install playwright && playwright install chromium. '
                                   'Until then, treat every visual check as not done.'}))
        return 2
    args.out.mkdir(parents=True, exist_ok=True)
    report = {'files': [], 'errors': [], 'sideways_scroll': []}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, width, height, motion, css in VIEWS:
            page = browser.new_page(viewport={'width': width, 'height': height}, reduced_motion=motion)
            page.on('pageerror', lambda e: report['errors'].append(str(e)))
            page.goto(url)
            if css:
                page.add_style_tag(content=css)

            def shot(tag):
                path = args.out / f'{tag}.png'
                page.screenshot(path=str(path))
                report['files'].append(str(path))
                return path

            if name == 'desktop':  # an early frame next to the settled one shows what moves
                page.wait_for_timeout(100)
                shot('desktop-start')
            page.wait_for_timeout(1500)
            last = shot(name)
            if page.evaluate('document.documentElement.scrollWidth > innerWidth'):
                report['sideways_scroll'].append(name)
            if name == 'desktop':  # does the focal point survive at thumbnail size?
                data = base64.b64encode(last.read_bytes()).decode()
                page.set_content(f'<body style="margin:0"><img width="96" src="data:image/png;base64,{data}">')
                thumb = args.out / 'thumb.png'
                page.locator('img').screenshot(path=str(thumb))
                report['files'].append(str(thumb))
            page.close()
        browser.close()
    print(json.dumps(report, indent=1))
    return 1 if report['errors'] or report['sideways_scroll'] else 0


if __name__ == '__main__':
    sys.exit(main())
