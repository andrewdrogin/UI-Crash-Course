# Builds ../index.html: one file holding both languages (src/uk.html, src/ru.html).
# The chosen language is kept in localStorage; the switch saves it and reloads.
import base64, pathlib
here = pathlib.Path(__file__).parent
old = "document.querySelectorAll('nav .lang a').forEach(a=>a.addEventListener('click',e=>{if(location.hash){e.preventDefault();location.href=a.getAttribute('href')+location.hash}}));"
new = "document.querySelectorAll('nav .lang a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();try{localStorage.setItem('gameui-lang',a.getAttribute('href')==='ru.html'?'ru':'uk')}catch(_){}location.reload()}));"
pay = {}
for lang in ('uk', 'ru'):
    s = (here / f'{lang}.html').read_text(encoding='utf-8')
    assert s.count(old) == 1, lang
    pay[lang] = base64.b64encode(s.replace(old, new).encode('utf-8')).decode()
out = f'''<!DOCTYPE html>
<html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ігровий UI за тиждень</title>
<meta name="claude:search" content="Посібник з ігрового UI/UX для дизайнера, що переходить у геймдев, українською і російською.">
</head><body>
<script>
(function(){{
 var P={{uk:"{pay['uk']}",ru:"{pay['ru']}"}};
 var l='uk';try{{l=localStorage.getItem('gameui-lang')==='ru'?'ru':'uk'}}catch(_){{}}
 function go(){{
  var b=atob(P[l]),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
  document.open();document.write(new TextDecoder().decode(u));document.close();
  if(location.hash){{var t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t)setTimeout(function(){{t.scrollIntoView()}},50)}}
 }}
 document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go();
}})();
</script>
</body></html>
'''
(here.parent / 'index.html').write_text(out, encoding='utf-8')
print('ok', len(out))
