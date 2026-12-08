"""Check the live lesson, real videos and Worker interpreter in Chromium."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--url',default='http://127.0.0.1:8197/')
parser.add_argument('--browser',default='/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge')
args=parser.parse_args()
base=args.url.rstrip('/')+'/'
checks=[]
scene_count=len(json.loads((ROOT/'video/story.json').read_text()))
def passed(name):
    checks.append(name)
    print('PASS',name,flush=True)
with sync_playwright() as tool:
    browser=tool.chromium.launch(executable_path=args.browser,headless=True,ignore_default_args=['--disable-back-forward-cache'])
    p=browser.new_page(viewport={'width':1440,'height':1000})
    errors=[]
    requests=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('request',lambda r: requests.append(r.url))
    loc=p.locator
    for lang in ['zh','en']:
        requests.clear()
        p.goto(base+'?lang='+lang,wait_until='networkidle')
        assert loc('#lesson-video').get_attribute('data-language')==lang
        assert not any('.mp4' in url for url in requests), requests
    passed('Both initial language links choose the matching film without fetching MP4')
    assert len(loc('.edge-row').all())==3
    for row,num in zip(loc('.edge-row b').all(),['44','99','95.04']):
        assert row.inner_text()==num
    loc('#next').focus()
    for step, control in [(2,'next'),(3,'prev'),(2,'prev'),(1,'prev'),(0,'next'),(1,'next')]:
        p.keyboard.press('Enter')
        assert f'Scanned {step}/3' in loc('#trace').inner_text()
        assert p.evaluate('document.activeElement.id')==control
    passed('Continuous Enter moves focus to the available control at both scan boundaries')
    loc('#preset').select_option('challenge')
    loc('#next').click()
    assert 'BUF_X1 @ (8, 4)' in loc('#trace').inner_text()
    loc('#next').click()
    assert '1 inserted' in loc('#trace').inner_text()
    loc('#prev').click()
    loc('#auto').click()
    p.wait_for_function("document.querySelector('#next').disabled")
    assert '1 inserted' in loc('#trace').inner_text()
    for lim,want in [('98.9999999995','Pass'),('98.999999998','Insert'),('99','Pass')]:
        loc('#limit').fill(lim)
        assert loc('.edge-row span').nth(1).inner_text()==want
    for lim,want in [('98.999999999','Insert'),('98.9999999989999','Insert'),('98.9999999990001','Pass')]:
        loc('#limit').fill(lim)
        row=loc('.edge-row').nth(1)
        left,op,right=row.locator('.decision').inner_text().split()
        assert row.locator('span').inner_text()==want
        assert left=='99.00000000000001'
        assert (float(left)>float(right))==(op=='>')==(want=='Insert')
    passed('The visible round-trip operands match the actual near-boundary decision')
    passed('Teacher hand trace, step/back/auto, along-route site and exact tolerance')
    loc('#limit').fill('-1');assert loc('#limit').get_attribute('aria-invalid')=='true'
    loc('#language').select_option('zh')
    assert loc('#limit').input_value()=='-1' and '无效' in loc('#error').inner_text()
    loc('#limit').fill('96')
    assert loc('#error').inner_text()=='' and loc('#limit').get_attribute('aria-invalid') is None
    for axis,val in [('x','2.45'),('y','1.04')]:
        inp=loc(f'input[data-i="1"][data-field="{axis}"]');inp.fill(val);assert inp.evaluate('x=>x===document.activeElement')
    loc('#language').select_option('en')
    assert loc('input[data-i="1"][data-field="y"]').input_value()=='1.04'
    loc('#try-heavy').click();assert loc('.edge-row b').all_text_contents()==['44','118.8','95.04']
    passed('Invalid drafts, translated diagnostics, focus, decimal coordinate preservation and branch counterexample')
    for i,answer in enumerate([1,1,0,2,1,0]):
        f=loc('[data-q]').nth(i);f.locator('select').select_option(str(answer));f.locator('button').click()
        assert f.locator('button').evaluate('x=>x===document.activeElement')
    assert len(loc('.feedback.good').all())==6
    loc('#language').select_option('zh')
    assert all('正确' in x for x in loc('.feedback.good').all_text_contents())
    passed('All six questions, explanations, focus and language switch')
    for width in [375,390,768,1440]:
        p.set_viewport_size({'width':width,'height':900})
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
        assert loc('#chapters button').count()==scene_count and loc('#chapters').is_visible()
    passed('No horizontal overflow and all film chapters available at 375/390/768/1440')
    loc('#language').select_option('en')
    p.wait_for_function("document.querySelector('video').dataset.language==='en'")
    loc('#chapters button').nth(3).click()
    p.wait_for_function("document.querySelector('video').currentTime>10 && document.querySelector('video').videoWidth===1920")
    loc('#video-speed').select_option('1.5')
    loc('#caption-mode').select_option('off')
    loc('#voice-language').select_option('zh')
    p.wait_for_function("document.querySelector('video').dataset.language==='zh'")
    assert loc('video').evaluate("v=>v.currentTime>10 && v.playbackRate===1.5 && [...v.textTracks].every(t=>t.mode!=='showing')")
    passed('Decoded playback, chapter seek, voice switching, speed and captions')
    p.goto(base+'reading/?lang=en')
    assert loc('[data-reading-lang="en"]').is_visible() and 'def scan' in loc('#code-reference').inner_text()
    assert '98.9999999995' in loc('#notes').inner_text()
    for width in [375,390]:
        p.set_viewport_size({'width':width,'height':850});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    p.goto(base+'python/?lang=en')
    def ready():p.wait_for_function("!document.querySelector('#run').disabled",timeout=60000)
    def output(s):
        p.wait_for_function("s=>document.querySelector('#output').textContent.includes(s)",arg=s)
        ready()
    def run(code):
        ready();loc('#code').fill(code);loc('#run').click()
    ready();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    loc('#run').click();output('BUF_X1: 3')
    loc('#example').select_option('asymmetric');loc('#run').click();output('98.9999999995 0')
    loc('#example').select_option('exercise')
    loc('#code').fill(loc('#code').input_value().replace('return False','return slew > limit + 1e-9'))
    loc('#run').click();output('96 1')
    run('raise RuntimeError("probe")');p.wait_for_function("document.querySelector('#errors').textContent.includes('RuntimeError: probe')")
    run('while True: pass');p.wait_for_function("document.querySelector('#errors').textContent.includes('exceeded 5 seconds')",timeout=12000)
    run('print("after-timeout")');output('after-timeout')
    run('while True: pass');loc('#stop').click();ready()
    assert loc('#code').input_value()=='while True: pass'
    run('print("after-stop")');output('after-stop')
    loc('#live').check();loc('#code').fill('print("live-edits")');output('live-edits');loc('#live').uncheck()
    passed('Mobile reading/Python, real CPython reference/sweep/exercise, exception, timeout, stop and live edits')
    p.evaluate('window.__probe=1;window.addEventListener("pageshow",e=>window.__persisted=e.persisted)')
    loc('#back').click();p.wait_for_url(base+'?lang=en');p.evaluate('history.back()')
    p.wait_for_function("location.pathname.endsWith('/python/') && window.__probe===1 && window.__persisted===true")
    run('print("after-back")');output('after-back')
    passed('Real BFCache navigation restores Worker execution')
    q=browser.new_context();q.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('denied')}})")
    tab=q.new_page();tab.goto(base+'?lang=en')
    tab.locator('#preset').select_option('equal');tab.locator('#next').click();assert '0 inserted' in tab.locator('#trace').inner_text()
    tab.goto(base+'python/?lang=en');tab.wait_for_function("!document.querySelector('#run').disabled",timeout=60000)
    passed('Blocked storage supports lab and Python')
    assert not errors,errors
    browser.close()
(ROOT/'docs/qa/browser.json').write_text(json.dumps(dict(status='passed',checks=checks,errors=errors,browser='Microsoft Edge headless'),indent=2)+'\n')
