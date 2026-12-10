from pathlib import Path
from playwright.sync_api import sync_playwright
import json, statistics, time, platform
ROOT=Path(__file__).resolve().parent
out=ROOT/'evidence';out.mkdir(exist_ok=True)
results=[]
def check(name, value):
    results.append({'test':name,'pass':bool(value)})
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    for scale in [1,1.25,1.5,2]:
        for theme in ['light','dark']:
            page=browser.new_page(viewport={'width':800,'height':850},device_scale_factor=scale,color_scheme=theme)
            page.goto((ROOT/'prototype.html').as_uri())
            check(f'auto {theme} DPR {scale}',page.locator('body').get_attribute('data-theme')==theme)
            page.select_option('#theme',theme)
            check(f'no overflow {theme} DPR {scale}',page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
            page.screenshot(path=str(out/f'{theme}-{int(scale*100)}.png'),full_page=True)
            page.close()
    page=browser.new_page(viewport={'width':800,'height':850})
    page.goto((ROOT/'prototype.html').as_uri())
    page.keyboard.press('Tab');check('first keyboard focus',page.evaluate('document.activeElement.id')=='theme')
    page.keyboard.press('Tab');check('second keyboard focus',page.evaluate('document.activeElement.id')=='accent')
    page.locator('#accent').evaluate("(e)=>{e.value='#ffffff';e.dispatchEvent(new Event('change'))}")
    check('invalid accent rejected', 'rejeitada' in page.locator('#colorStatus').inner_text())
    page.click('#start');page.screenshot(path=str(out/'ceremony.png'))
    page.fill('#reentry','wrong');page.click('#confirm')
    page.fill('#reentry','wrong');page.click('#confirm')
    page.fill('#reentry','wrong');page.click('#confirm')
    check('three wrong attempts',not page.locator('#ceremony').is_visible())
    page.click('#start');page.fill('#reentry','FICTICIO-NAO-E-CHAVE-005C');page.click('#confirm')
    check('guard required',page.locator('#ceremony').is_visible())
    page.check('#guard');page.click('#confirm');check('guard + exact match',not page.locator('#ceremony').is_visible())
    page.click('#start');page.evaluate('lab.expire()');page.wait_for_timeout(150);check('simulated expiry',not page.locator('#ceremony').is_visible())
    page.click('#start');page.evaluate("window.dispatchEvent(new Event('blur'))");check('simulated external blur',not page.locator('#ceremony').is_visible())
    page.click('#enter');page.click('#slow');page.click('#lock')
    check('immediate logical hide',not page.locator('#private').is_visible())
    page.screenshot(path=str(out/'locking.png'))
    page.wait_for_timeout(1600);check('late event discarded','atrasado' in page.locator('#status').inner_text())
    page.click('#enter');page.click('#slow');page.click('#cancel');page.wait_for_timeout(1600);check('cancel before synthetic commit','Cancelado' in page.locator('#status').inner_text())
    for _ in range(60):
        page.evaluate("document.getElementById('enter').click();document.getElementById('lock').click()")
        page.wait_for_timeout(330)
    samples=page.evaluate('lab.metrics')
    stats={'n':len(samples),'median_ms':statistics.median(samples),'p95_ms':sorted(samples)[int(.95*len(samples)+.999999)-1],'max_ms':max(samples),'samples_ms':samples}
    contrast=page.evaluate("({lightText:lab.ratio('1E293B','F8FAFC'),darkText:lab.ratio('E2E8F0','10141C'),lightAccent:lab.ratio('475569','EEF1F5'),darkAccent:lab.ratio('79A8ED','171D28')})")
    result={'environment':platform.platform(),'chromium':browser.version,'tests':results,'latency':stats,'contrast':contrast}
    (out/'results.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({**result,'latency':{k:v for k,v in stats.items() if k!='samples_ms'}},indent=2))
    browser.close()
