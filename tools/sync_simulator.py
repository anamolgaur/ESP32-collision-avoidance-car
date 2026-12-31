# Rebuilds website/simulator/index.html from simulator/original.html (local fonts and three.js, public wording, matte look).
# Run: python3 tools/sync_simulator.py
import pathlib,re,sys
HERE=pathlib.Path(__file__).resolve().parent
SRC=HERE/'simulator/original.html' if (HERE/'simulator/original.html').exists() else pathlib.Path('/mnt/project-files/robot-car/viewer/view.html')
OUT=HERE/'website/simulator/index.html' if (HERE/'website').exists() else pathlib.Path('/home/user/cs/site/simulator/index.html')
src=SRC.read_text()
def swap(o,n):
    global src
    assert src.count(o)==1,o[:60]
    src=src.replace(o,n)
swap("https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js","/simulator/vendor/three.min.js")
swap("https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js","/simulator/vendor/OrbitControls.js")
src=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>','<link rel="stylesheet" href="/assets/fonts/fonts.css">\n<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',src)
src=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Take the robot car apart in your browser. Real-size 3D model with 23 numbered wires, parts list and Arduino code for an ESP32 collision-avoiding car.">',src)
swap("<title>Robot car in 3D, view only</title>","<title>Car simulator | ESP32 collision-avoiding car</title>")
swap("<h1>Robot car in 3D</h1>","<h1>Robot car simulator</h1>")
i=src.index('<div id="title"><svg'); j=src.index('</svg>',i)+6
src=src[:i]+'<div id="title"><a href="/" id="home" title="Back to the website" aria-label="Back to the website"><img src="/assets/favicon.svg" width="24" height="24" alt=""><span>Website</span></a>'+src[j:]
swap("</style>","#home{display:flex;align-items:center;gap:6px;color:inherit;text-decoration:none;padding:3px 8px 3px 2px;border-radius:3px}#home:hover{background:var(--hover)}\nbody{font-family:\"Helvetica Neue\",Helvetica,Arial,sans-serif}\n</style>")
R=[("(I've drawn an L298N)","(drawn here as an L298N)"),
("I haven't run this code on your car, so tell me what it does and we'll fix whatever is off.","This code has not been run on the real car yet, so be ready to fix whatever is off."),
("I guessed the values, so check the colour bands","The values are the usual ones, so check the colour bands"),
("If your bands are different colours, tell me what they are and I\\'ll check the values.","If your bands are different colours, look up the value before you use them."),
("If yours look different, tell me and I'll change the model.","If yours look different, open an issue on GitHub and the model can be changed."),
("Some of this is my best guess, because your video doesn","Some of this is a best guess, because the source video doesn"),
("Your video doesn\\'t show it","The source video doesn\\'t show it"),
("Your two resistors bring it down","The two resistors bring it down"),
("Yours means it came out of your old car","Not priced means it came with the original car"),
("Like the kit in your photo. Not priced","Like the kit shown in the parts list. Not priced"),
("every part from your old car,","every part in the parts list,"),
("From your old car, so not priced","From the original car, so not priced"),
("This tab walks you through rebuilding your car,","This tab walks you through building the car,"),
("The ESP32 is drawn from your own board","The ESP32 is drawn from the 30-pin board used in this build"),
("The brain, drawn from your own board","The brain, drawn from the 30-pin board used in this build"),
("but your 7.4 V battery is fine there","but a 7.4 V battery is fine there"),
("are my guesses from your video, so measure your","are guesses from a video, so measure yours"),
("like the ones in your photo","like the ones in this build"),
("estimated from your video","estimated from a video"),("In your video it hung loose","In the source video it hung loose"),
("your old car","the original car"),("your video","the source video"),("your car","the car"),("in your photo","in this build")]
for a,b in R: src=src.replace(a,b)
# calmer, matte look
src=src.replace("new T.HemisphereLight(0xffffff,0x9aa0a6,.22)","new T.HemisphereLight(0xffffff,0x8a8d92,.5)").replace("new T.DirectionalLight(0xffffff,.8)","new T.DirectionalLight(0xffffff,.62)")
MATTE="""<script>(function f(){if(!window.car||!car.parts){return setTimeout(f,150)}try{window.__matte=function(){car.root.parent.traverse(function(o){var ms=o.material?[].concat(o.material):[];ms.forEach(function(m){if(m.roughness===undefined||m.userData.__mt)return;m.userData.__mt=1;m.roughness=Math.max(m.roughness,.78);m.metalness=m.metalness*.22;if(m.clearcoat!==undefined)m.clearcoat=0;if(m.envMapIntensity!==undefined)m.envMapIntensity=.3;if(m.userData.me!==undefined)m.userData.me=m.metalness;m.needsUpdate=true})})};__matte();setTimeout(__matte,600)}catch(e){console.error(e)}})()</script>"""
swap("</body>",MATTE+"</body>")
# dark and scarlet by default
src=re.sub(r"setNight\(m\?m==='dark':matchMedia\('\(prefers-color-scheme:dark\)'\)\.matches\)","setNight(m?m==='dark':true)",src)
for a,b in [('#24507a','#5a1d14'),('#4b8cc6','#ff5a3c'),('#58a6ea','#ff6a4d'),('#35414d','#33302f'),('#2c3d4d','#2e2a29'),('#5aa5e6','#ff6a4d'),('--bg:#2b2e32;--pane:#222427','--bg:#1a1a1c;--pane:#131315'),('--title:#1b1d20','--title:#0b0b0c'),('--float:#2b2e32','--float:#1a1a1c'),('--thin:#383c41','--thin:#2b2b2e'),('--line:#43484e','--line:#34343a'),('--edge:#545b63','--edge:#4a4a50'),('#stage.dark{--sky:#494c50;--stage:#5d6166}','#stage.dark{--sky:#222226;--stage:#34343a}')]:
    src=src.replace(a,b)
OUT.parent.mkdir(parents=True,exist_ok=True);OUT.write_text(src);print(len(src))
