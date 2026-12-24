#!/usr/bin/env python3
"""Add (or refresh) the open-tracking beacon in every HTML page of a preview site.

Usage: TRACK_ENDPOINT=https://your-server/track/event inject_track.py <slug> <live_dir>
The beacon posts to $TRACK_ENDPOINT as page "pv-<slug>" (see the preview-open-tracker repo for a server).
Visits with ?notrack=1 are skipped (and remembered), so your own checks are not counted.
"""
import os, re, sys

TPL = """<!--atv-track--><script>(function(){try{
if(location.search.indexOf('notrack')>-1){try{localStorage.setItem('pvnt','1')}catch(e){}return}
try{if(localStorage.getItem('pvnt')==='1')return}catch(e){}
var P='pv-%s',U='%s',t0=Date.now(),S=Math.random().toString(36).slice(2),V;
try{V=localStorage.getItem('pvv');if(!V){V=Math.random().toString(36).slice(2);localStorage.setItem('pvv',V)}}catch(e){V=S}
var w=window.innerWidth,D=w<700?'mobile':(w<1100?'tablet':'desktop');
function send(t){var b=JSON.stringify({page:P,type:t,session:S,visitor:V,device:D,seconds:Math.round((Date.now()-t0)/1000),ref:(location.pathname||'/').slice(0,80)});
try{if(navigator.sendBeacon&&navigator.sendBeacon(U,new Blob([b],{type:'text/plain'})))return}catch(e){}
try{fetch(U,{method:'POST',headers:{'Content-Type':'text/plain'},body:b,keepalive:true,mode:'cors'})}catch(e){}}
send('open');var hb=setInterval(function(){if(document.visibilityState==='visible')send('heartbeat')},15000);
addEventListener('pagehide',function(){clearInterval(hb);send('leave')});
}catch(e){}})();</script><!--/atv-track-->"""


def inject(slug, live):
    snippet = TPL % (slug, os.environ.get('TRACK_ENDPOINT', 'https://tracker.example.com/track/event'))
    n = 0
    for root, _, files in os.walk(live):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            s = open(p, encoding="utf-8").read()
            s = re.sub(r"<!--atv-track-->.*?<!--/atv-track-->", "", s, flags=re.S)
            if "</body>" in s:
                s = s.replace("</body>", snippet + "</body>", 1)
            else:
                s += snippet
            open(p, "w", encoding="utf-8").write(s)
            n += 1
    return n


if __name__ == "__main__":
    print(inject(sys.argv[1], sys.argv[2]), "pages tagged")
