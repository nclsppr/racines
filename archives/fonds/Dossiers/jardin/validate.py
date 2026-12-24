from playwright.sync_api import sync_playwright
from pathlib import Path
import json,sys
D=json.load(open('base.json'))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 page=b.new_page(viewport={'width':1360,'height':930})
 errors=[]
 page.set_default_timeout(10000)
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.on('response',lambda r: errors.append([r.url,r.status]) if r.status>=400 else None)
 page.goto('http://127.0.0.1:4129')
 page.evaluate('document.fonts.ready')
 print(page.evaluate("()=>[people.length,Object.keys(S).length,Object.keys(paths).length,Object.values(paths).flat().length,document.querySelectorAll('.sector').length]"))
 page.click('nav [data-nav="4"]');page.click('#page [data-album="1"]')
 page.evaluate("()=>Promise.all(Object.values(images).map(src=>{let img=new Image;img.src=src;return img.decode()}))")
 page.evaluate("document.head.insertAdjacentHTML('beforeend','<style id=sheet>.trio{grid-template-columns:repeat(4,1fr);gap:10px}.job div{padding:9px}.job h3{font-size:17px}.job small,header,#sky,.seg,footer{display:none}</style>')")
 page.screenshot(path='jobs.jpg',quality=78,full_page=True)
 page.evaluate("document.querySelector('#sheet').remove()")
 for i in range(14):
  page.click(f'#page [data-job="{i}"]');assert page.locator('dialog').is_visible()
  page.keyboard.press('Escape')
 for w in [1440,1024,812,390,345]:
  page.set_viewport_size(dict(width=w,height=844))
  for i in range(6):
   page.evaluate('go('+str(i)+')')
   if page.evaluate('document.body.scrollWidth>innerWidth'):errors.append([w,i,'overflow'])
 page.set_viewport_size(dict(width=390,height=844))
 page.click('[data-home]');page.select_option('#gens','4')
 page.screenshot(path='m.jpg',quality=86)
 page.click('#pistes')
 assert page.locator('#fan [data-id="14"]').count()==0
 page.click('#goSearch');page.fill('#q','Gerstlis');page.keyboard.press('Enter')
 assert page.evaluate('selected===135344&&pistes')
 page.click('#profile [data-act="path"]');assert page.locator('#modal .member').count()==18
 page.keyboard.press('Escape');page.click('#goSearch');page.fill('#q','Lucien Leydinger');page.keyboard.press('Enter');print(page.locator('#profile h2').inner_text())
 if page.evaluate('selected')!=6:errors.append('search Lucien Leydinger')
 page.evaluate("pick(6)");page.click('#profile [data-act="story"]');page.click('dialog [data-letter="10"]');assert "sauvetage" in page.locator('textarea').input_value()
 page.keyboard.press('Escape')
 print(page.evaluate("""()=>{let bad=[];for(let p of people){selected=p.id;profile();if(document.body.scrollWidth>innerWidth||!document.querySelector('#profile h2').textContent.trim())bad.push(selected)}return bad}"""))
 print('erreurs',errors)
 b.close()
