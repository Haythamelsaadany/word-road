import re
src=open("/home/claude/wordroad/index.html").read()
fonts="<style>\n"+"".join(f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(fonts/{f}.woff2) format('woff2');{rng}}}\n" for fam,w,f,rng in [
 ("Fredoka",500,"fredoka-latin-500-normal",""),("Fredoka",600,"fredoka-latin-600-normal",""),("Fredoka",700,"fredoka-latin-700-normal",""),
 ("Cairo",600,"cairo-arabic-600-normal","unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;"),("Cairo",700,"cairo-arabic-700-normal","unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;"),
 ("Cairo",600,"cairo-latin-600-normal","unicode-range:U+0000-00FF;"),("Cairo",700,"cairo-latin-700-normal","unicode-range:U+0000-00FF;")])+"</style>"
src=re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?\n<link href="https://fonts.googleapis.com[^>]*>',fonts,src,flags=re.S)
pwa='''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#1b2440">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Word Road">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" href="icons/icon-192.png">'''
src=src.replace("<title>",pwa+"\n<title>",1)
src=src.replace('user-scalable=no">','user-scalable=no,viewport-fit=cover">',1)
src=src.replace("</body>",'''<script>if("serviceWorker" in navigator&&location.protocol==="https:"&&!window.Capacitor)navigator.serviceWorker.register("sw.js").catch(()=>{});</script>\n</body>''',1)
src=src.replace("#top{flex:none;display:flex;align-items:center;gap:6px;padding:8px 10px;","#top{flex:none;display:flex;align-items:center;gap:6px;padding:max(8px,env(safe-area-inset-top)) 10px 8px;",1)
assert "fonts.googleapis" not in src
open("www/index.html","w").write(src)
print("built")
