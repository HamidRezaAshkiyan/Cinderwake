"""Run with Python, Playwright and Chromium. Uses a synthetic origin for local saves."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=shutil.which("chromium"))
    page=browser.new_page(viewport={"width":960,"height":540})
    errors=[]
    page.on('pageerror',lambda e: errors.append(e))
    page.route("https://game.test/",lambda r:r.fulfill(content_type="text/html",body=Path(__file__).with_name("Cinderwake.html").read_text()))
    page.goto('https://game.test/')
    ev=page.evaluate
    page.keyboard.press('Enter',delay=100)
    page.wait_for_timeout(80)
    page.keyboard.press('Enter',delay=100)
    assert ev("mode==='fight'")
    ev("wave=5;p.hp=51;p.rate=1.48;p.wep=[2,5];hard=true;next();p.hp=15")
    page.reload()
    ev("""window.padTest={buttons:Array.from({length:16},()=>({pressed:false})),axes:[0,0,0,0]};navigator.getGamepads=()=>[padTest];padTest.buttons[2].pressed=true""")
    page.wait_for_timeout(120)
    assert ev("mode==='fight'&&wave===6&&hard&&p.hp===61&&p.rate===1.48&&p.wep[1]===5")
    print("Checkpoint restored")
    print(ev("""()=>{muted=true;padTest.buttons[2].pressed=false
    const press=i=>{padTest.buttons[i].pressed=true;input();padTest.buttons[i].pressed=false;input()}
    let result=[]
    for(let w=0;w<8;w++){
      begin();choice=w;press(0);padTest.buttons[7].pressed=true
      let hens=0
      for(let t=0;t<50000&&wave<=25;t++){
        time+=dt;lock-=dt;p.inv=2
        let f=foes.find(f=>f.born<=0),a=f?angle(p,f):t/60
        padTest.axes=[C(a),S(a),0,0];padTest.buttons[4].pressed=t%16===0;padTest.buttons[6].pressed=t%63===0
        input()
        if(t%90===0||elapsed<.05)draw()
        if(foes.some(f=>f.i===8&&f.born<=0)&&hens<wave){draw();hens=wave}
        if(mode==='loot'){draw();lock=0;choice=Math.max(0,offers.findIndex(id=>[0,1,4].includes(id)));press(0)}
      }
      if(wave<26||hens<23)throw Error('Stopped '+w+' at '+wave+' hen '+hens)
      result.push([w,wave,kills])
    }return result}"""))
    ev("""()=>{for(const n of [48,99,100,1000]){
      wave=n-1;next();p.inv=100
      for(let t=0;t<400;t++){time+=dt;input();if(t%20===0)draw()}
    }p.hp=0;input();draw()}""")
    assert ev("mode==='lost'&&!localStorage.cinderRun&&peak===1000")
    assert not errors,errors
    print("Passed")
