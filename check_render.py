from playwright.sync_api import sync_playwright
from pathlib import Path
url='http://127.0.0.1:8765/index.html'
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 for name,width,height in [('pc',1440,900),('mobile',390,844)]:
  page=b.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
  page.goto(url,wait_until='domcontentloaded');page.wait_for_timeout(1700)
  page.screenshot(path=f'/mnt/data/umi-fixed-work/{name}-hero.png',full_page=False)
  for sel,key in [('.feature-editorial','features'),('.quiet-inquiry-band','cta')]:
   page.locator(sel).first.scroll_into_view_if_needed();page.wait_for_timeout(300)
   page.screenshot(path=f'/mnt/data/umi-fixed-work/{name}-{key}.png',full_page=False)
  print(name, 'title color',page.locator('.quiet-inquiry-band h2').evaluate('(el)=>getComputedStyle(el).color'), 'cta',page.locator('.feature-editorial a').first.evaluate('(el)=>getComputedStyle(el).fontSize'))
  page.close()
 b.close()
