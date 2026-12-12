# review HTML 编号跳转实测（D07 起，每批收批前跑）。
# 用法：PLAYWRIGHT_BROWSERS_PATH=BDCN/workspace/tools/pwb BDCN/workspace/tools/pwenv/bin/python -I review_jump_test.py <review.html 绝对路径> <截图目录>
# 测：目标卡不被页头遮挡、浮动条可见、上一条／下一条、↩返回与浏览器后退回原位、Esc 关闭。
import sys, json
from playwright.sync_api import sync_playwright
html, outdir = sys.argv[1], sys.argv[2]
R = {}
def st(pg):
    return pg.evaluate("""()=>{const bar=document.querySelector('.bar').getBoundingClientRect();
      const nav=document.getElementById('nav');const nb=nav.getBoundingClientRect();
      const f=document.querySelector('.item.focus');const fb=f?f.getBoundingClientRect():null;
      return {y:Math.round(scrollY),barBottom:Math.round(bar.bottom),navShown:getComputedStyle(nav).display!=='none',
        navTop:Math.round(nb.top),navBottom:Math.round(nb.bottom),navRight:Math.round(nb.right),vw:innerWidth,vh:innerHeight,
        focus:f?f.id:null,focusTop:fb?Math.round(fb.top):null,pos:document.getElementById('navpos').textContent,
        hash:location.hash}}""")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1400,'height':900})
    pg.goto('file://'+html); pg.wait_for_load_state('load')
    # pick a link whose first target is far away (>2000px) and has >=2 hits
    idx = pg.evaluate("""()=>{const L=[...document.querySelectorAll('a.idl')];
      for(let i=0;i<L.length;i++){const l=L[i];const it=l.closest(".item");if(!it||!l.checkVisibility())continue;
        const id=l.dataset.id;const t=[...document.querySelectorAll('article.item')].filter(a=>a!==it&&(a.id==='u-'+id||a.id.startsWith('u-'+id+'#')||(a.dataset.rel||'').split(' ').some(r=>r===id||r.startsWith(id+'#'))));
        if(t.length>=2&&Math.abs(t[0].getBoundingClientRect().top-l.getBoundingClientRect().top)>3000)return i;}
      return -1}""")
    R['linkIndex']=idx
    link = pg.locator('a.idl').nth(idx)
    link.scroll_into_view_if_needed(); pg.mouse.wheel(0,-200); pg.wait_for_timeout(200)
    R['linkId']=link.get_attribute('data-id')
    s0=st(pg); R['origin']=s0
    pg.screenshot(path=outdir+'/0-origin.png')
    link.click(); pg.wait_for_timeout(300)
    s1=st(pg); R['afterJump']=s1; pg.screenshot(path=outdir+'/1-jump.png')
    pg.click('#next'); pg.wait_for_timeout(300)
    s2=st(pg); R['afterNext']=s2; pg.screenshot(path=outdir+'/2-next.png')
    pg.click('#prev'); pg.wait_for_timeout(300); R['afterPrev']=st(pg)
    pg.click('#back'); pg.wait_for_timeout(400); R['afterBackBtn1']=st(pg)
    pg.click('#back'); pg.wait_for_timeout(400); R['afterBackBtn2']=st(pg)
    pg.click('#back'); pg.wait_for_timeout(400); R['afterBackBtn3']=st(pg); pg.screenshot(path=outdir+'/3-back-origin.png')
    # browser back key: jump again then go_back
    link.click(); pg.wait_for_timeout(300); R['jump2']=st(pg)
    pg.go_back(); pg.wait_for_timeout(400); R['afterBrowserBack']=st(pg)
    pg.go_forward(); pg.wait_for_timeout(400); R['afterBrowserForward']=st(pg)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200); R['afterEsc']=st(pg); pg.screenshot(path=outdir+'/4-esc.png')
    b.close()
print(json.dumps(R,ensure_ascii=False,indent=1))
