from playwright.sync_api import sync_playwright
from pathlib import Path
src=Path('template.html').read_text().replace('__DATA__',Path('data.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
 p=b.new_page()
 p.on('pageerror',lambda e: print(e))
 p.set_content(src)
 for x,y in [(1180,800),(390,820)]:
  p.set_viewport_size(dict(width=x,height=y))
  p.screenshot(path=f'album{x}.png',full_page=True)
 print(p.locator('h1').inner_text(timeout=1200))
 p.locator('#old').click(timeout=1500)
 p.wait_for_function("document.querySelector('h1').innerText.includes('Manck')", timeout=2000)
 print(p.locator('h1').inner_text())
 p.locator('#search').click(timeout=1200)
 p.locator('#query').fill('Nicolas PIEPER',timeout=1200)
 p.keyboard.press('Enter')
 p.wait_for_function("document.querySelector('h1').innerText.endsWith('de Nicolas Pieper')", timeout=2000)
 print(p.locator('h1').inner_text())
