from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 page=b.new_page(viewport={'width':1420,'height':940})
 page.on('pageerror',lambda e: print('ERR',e,e.stack));page.on('console',lambda m:print(m.text[:300]) if m.type=='error' else None);page.set_default_timeout(4500)
 if 'offline'in sys.argv:page.set_content(Path('../../Racines-Pieper.html').read_text())
 else:page.goto('http://127.0.0.1:4129')
 def shot(n):page.evaluate('document.fonts.ready');page.wait_for_timeout(300);page.screenshot(path=n+'.jpg',quality=84)
 shot('base');print(page.locator('#profile').inner_text()[:100])
 page.click('#mode1');shot('orb')
 page.click('#mode0');page.click('#fan [data-id="6"]');page.click('#profile [data-act="story"]');shot('story');page.keyboard.press('Escape')
 for t in range(1,6):
  page.click('nav [data-nav="%s"]'%t);shot(str(t))
 page.click('.brand')
 page.set_viewport_size(dict(width=390,height=844));page.select_option('#gens','4');shot('phone')
 page.click('#goSearch');page.fill('#q','guerst');page.keyboard.press('Enter');print(page.locator('#profile h2').inner_text())
 b.close()
