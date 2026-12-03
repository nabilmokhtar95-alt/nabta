#!/usr/bin/env python3
# Level-hold (2 consecutive misses keep the level) + sound pass across the three pilots.
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, 'src', 'nabta-garden.html')
s = open(SRC, encoding='utf-8').read()

if '/* pilot-polish */' in s:
    print('already patched'); sys.exit(0)

def rep(old, new, n=1):
    global s
    assert old in s, 'NOT FOUND: ' + old[:90]
    s = s.replace(old, new, n)

# --- 1) new sound cues ---
rep(" hit:()=>{tone(180,.2,'square',.1,0,60);noise(.15,.25)}\n};",
    """ hit:()=>{tone(180,.2,'square',.1,0,60);noise(.15,.25)},
 /* pilot-polish: warmer feedback cues */
 yes:()=>{tone(523,.1,'triangle',.13);tone(659,.1,'triangle',.13,.07);tone(784,.16,'triangle',.14,.14);tone(1047,.22,'sine',.1,.21)},
 place:()=>{tone(760,.05,'triangle',.12);tone(1180,.09,'sine',.1,.04)},
 bite:()=>{tone(980,.06,'sine',.1);tone(1180,.06,'sine',.11,.09)},
 nope:()=>{tone(330,.14,'sine',.08,0,247);tone(247,.2,'sine',.07,.13)},
 win:()=>{[523,659,784,1047,1319].forEach((f,i)=>tone(f,.2,'triangle',.12,i*.08));tone(1568,.4,'sine',.08,.44)}
};""")

# --- 2) haptics for the new cues ---
rep("{const HAP={no:[40,30,40],harvest:18,",
    "{const HAP={no:[40,30,40],nope:[24,30,24],yes:16,place:8,bite:10,win:[20,40,20,40,40],harvest:18,")

# --- 3) level-hold state ---
rep("const glv=id=>(S.glvl&&S.glvl[id])||1;",
    """const glv=id=>(S.glvl&&S.glvl[id])||1;
/* pilot-polish: two misses in a row hold the level instead of letting a lucky finish raise it */
let LVLSTREAK=0,LVLHOLD=false;""")

# --- 4) gate the level-up in finishGame, reset after ---
rep("if(stars===3&&gl<5){S.glvl[id]=gl+1;lvMsg=`<li>⬆️ مستوى ${ar(gl+1)}</li>`}else if(stars<=1&&gl>1){S.glvl[id]=gl-1;lvMsg=''}",
    "if(stars===3&&gl<5&&!LVLHOLD){S.glvl[id]=gl+1;lvMsg=`<li>⬆️ مستوى ${ar(gl+1)}</li>`}else if(stars<=1&&gl>1){S.glvl[id]=gl-1;lvMsg=''}LVLSTREAK=0;LVLHOLD=false;")

# --- 5) reset at game start ---
rep("function startQuiz(id){Q={id,n:0,total:id==='mix'?10:6,miss:0,busy:false,mix:id==='mix'};nextQ()}",
    "function startQuiz(id){LVLSTREAK=0;LVLHOLD=false;Q={id,n:0,total:id==='mix'?10:6,miss:0,busy:false,mix:id==='mix'};nextQ()}")
rep("function startPuzzle2(){PZ={round:0,miss:0,set:PZSETS[glv('puzzle')-1]};Q={id:'puzzle',n:0,total:3,miss:0};nextPuzzle2()}",
    "function startPuzzle2(){LVLSTREAK=0;LVLHOLD=false;PZ={round:0,miss:0,set:PZSETS[glv('puzzle')-1]};Q={id:'puzzle',n:0,total:3,miss:0};nextPuzzle2()}")
rep("function startFishing2(){Q={id:'fishing',n:0,total:6,miss:0};FS={};fs2Next()}",
    "function startFishing2(){LVLSTREAK=0;LVLHOLD=false;Q={id:'fishing',n:0,total:6,miss:0};FS={};fs2Next()}")

# --- 6) count: sounds + streak ---
rep("FX.good(btn);SND.harvest();burst(center(btn),['#ffe066','#7ad35b','#fff'],18);speak(rnd(['برافو! عديتها صح!'",
    "FX.good(btn);LVLSTREAK=0;SND.yes();burst(center(btn),['#ffe066','#7ad35b','#fff'],18);speak(rnd(['برافو! عديتها صح!'")
rep("else{Q.miss++;Q.cnt=null;btn.classList.add('bad');FX.bad(btn);SND.no();speak('دي '",
    "else{Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;Q.cnt=null;btn.classList.add('bad');FX.bad(btn);SND.nope();speak('دي '")

# --- 7) puzzle: sounds + streak ---
# pz2Place success (unique via the pzBig removal)
rep("el.classList.add('done');el.classList.remove('pzBig');\n    document.querySelectorAll('#pzb .pzs').forEach(sl=>sl.classList.remove('pzPulse'));\n    SND.pop();",
    "el.classList.add('done');el.classList.remove('pzBig');\n    document.querySelectorAll('#pzb .pzs').forEach(sl=>sl.classList.remove('pzPulse'));\n    LVLSTREAK=0;SND.place();")
# completions (identical in pz2Place and pzTry2) - both become win
rep("SND.harvest();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1500)",
    "SND.win();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1500)")
rep("SND.harvest();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1400)",
    "SND.win();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1400)")
# pzTry2 success sound
rep("slot.appendChild(el);SND.pop();burst(center(slot),['#ffe066','#7ad35b','#fff'],10);",
    "slot.appendChild(el);LVLSTREAK=0;SND.place();burst(center(slot),['#ffe066','#7ad35b','#fff'],10);")
# pzTry2 wrong: streak + soft no
rep("else{PZ.miss++;SND.no();pzReset(el);",
    "else{PZ.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;SND.nope();pzReset(el);")

# --- 8) fishing: sounds + streak ---
rep("el.classList.add('bite');speak('خدّت!');",
    "el.classList.add('bite');SND.bite();speak('خدّت!');")
rep("f.caught=true;el.classList.remove('bite');el.classList.add('up');\n        retract();SND.harvest();burst(",
    "f.caught=true;el.classList.remove('bite');el.classList.add('up');\n        retract();LVLSTREAK=0;SND.yes();burst(")
rep("Q.miss++;el.classList.add('nah');",
    "Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;el.classList.add('nah');SND.nope();")

open(SRC, 'w', encoding='utf-8').write(s)
print('patched ok', len(s))
