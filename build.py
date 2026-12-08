#!/usr/bin/env python3
"""EER kvíz generátor: a kérdésbankból egyetlen, önálló index.html-t épít.
Futtatás:  python3 build.py   ->  index.html
Minden kérdésnél az ELSŐ válasz a helyes; a szkript véletlenszerűen (fix seed)
szétosztja az A-D betűk között, így a helyes válaszok eloszlása kiegyensúlyozott."""
import json, random

# (kérdés, [helyes, rossz, rossz, rossz], magyarázat)
Q = [
("Mi az Enhanced Entity-Relationship (EER) modell fő célja?",
 ["Az alap ER modell kiterjesztése főosztály–alosztály viszonnyal és öröklődéssel", "Az ER modell lecserélése hálós adatmodellre", "Az SQL lekérdezések automatikus gyorsítása", "A táblák automatikus normalizálása"],
 "Az EER az ER modellt bővíti új fogalmakkal: főosztály/alosztály, specializáció, generalizáció, kategória, öröklődés."),
("Hogyan áll egymással az S alosztály és a C főosztály?",
 ["S ⊆ C: az alosztály a főosztály részhalmaza", "S ⊇ C: az alosztály a főosztály bővítése", "S ∩ C = ∅: nincs közös egyed", "S = C minden esetben"],
 "Az alosztály minden egyede a főosztálynak is egyede, ezért S ⊆ C."),
("Mit örököl az alosztály a főosztálytól?",
 ["A főosztály attribútumait és kapcsolatait", "Csak az elsődleges kulcsot", "Semmit, csak a nevet", "Csak a kapcsolatokat, az attribútumokat nem"],
 "Az öröklődés az attribútumokra és a kapcsolatokra is kiterjed."),
("Mit nevezünk specializációnak?",
 ["Egy főosztályból megkülönböztető jellemzők alapján alosztályokat képezünk", "Több osztályt egyesítünk egyetlen közös osztállyá", "Egy egyedet több táblába másolunk", "Az idegen kulcsokat egyedi azonosítóra cseréljük"],
 "A specializáció felülről lefelé építkezik: a főosztályból alosztályok születnek."),
("Mi a generalizáció?",
 ["Több osztály közös tulajdonságait egy közös főosztályba emeljük (alulról felfelé)", "Egy osztályt további alosztályokra bontunk", "Az attribútumokat törlésre jelöljük", "Két kapcsolatot egyesítünk"],
 "A generalizáció a specializáció fordítottja: a közös jellemzők egy főosztályba kerülnek."),
("Melyik szabály vonatkozik az egyedazonosságra főosztály és alosztály között?",
 ["Az alosztály egyede ugyanaz a valós egyed, mint a főosztályé, és ugyanabban a speciális szerepben csak egyszer szerepelhet", "Az alosztály egyede mindig új azonosítót kap", "Egy egyed ugyanabban a szerepben többször is szerepelhet", "A főosztály egyede nem szerepelhet az alosztályban"],
 "Nincs két külön egyed: ugyanaz az egyed két szerepben (főosztály és alosztály) jelenik meg."),
("Mit jelent a specializációs hierarchia vagy öröklési lánc?",
 ["Többszintű specializáció, ahol az alosztály maga is lehet főosztály", "Csak egyszintű alosztály-főosztály pár", "Kapcsolatok láncolata két egyed között", "Az idegen kulcsok egymásra hivatkozása"],
 "Az alosztály további alosztályok főosztálya lehet, így többszintű fa vagy öröklési lánc jön létre."),
("Mit fejez ki a diszjunkt (disjoint) megkötés?",
 ["Egy egyed legfeljebb egy alosztálynak lehet tagja", "Egy egyed minden alosztálynak tagja", "Egy egyed legalább két alosztály tagja", "Az alosztályoknak nincs saját attribútumuk"],
 "Diszjunkt specializációnál az alosztályok egymást kizárják."),
("Mit jelent az átfedő (overlapping) specializáció?",
 ["Egy egyed egyszerre több alosztálynak is tagja lehet", "Az alosztályoknak azonos nevük van", "A főosztálynak nincs kulcsa", "Az alosztályok nem öröklik az attribútumokat"],
 "Átfedő esetben az alosztályok egyedhalmazai metszhetik egymást."),
("Mit jelent a teljes (total) specializáció?",
 ["Minden főosztálybeli egyed legalább egy alosztályba tartozik", "Minden alosztályban pontosan egy egyed van", "A főosztály törölhető", "Az alosztályok mindig diszjunktak"],
 "Teljes specializációnál nincs olyan főosztálybeli egyed, amely egyik alosztályba sem tartozik."),
("Mit jelent a részleges (partial) specializáció?",
 ["Lehet olyan főosztálybeli egyed, amely egyik alosztályba sem tartozik", "Minden egyed pontosan két alosztályba tartozik", "Csak az attribútumok egy része öröklődik", "Az alosztály nem lehet üres"],
 "Részleges esetben a főosztály egyes egyedei nem kerülnek alosztályba."),
("Mi az attribútum-definiált alosztály?",
 ["Az alosztály tagságát a főosztály egy attribútumának értéke dönti el (pl. munkakör = titkár)", "Az alosztályt a felhasználó tetszés szerint osztja ki", "Az alosztálynak nincs attribútuma", "Az alosztályt idegen kulcs hozza létre"],
 "Itt egy feltétel határozza meg, ki melyik alosztályba kerül."),
("Mi a felhasználó által definiált alosztály?",
 ["Az egyedek besorolását a felhasználó végzi, nincs automatikus feltétel", "A tagságot attribútumérték határozza meg", "Az alosztály mindig teljes", "Az alosztályt a rendszer generálja"],
 "Nincs tagsági feltétel: a felhasználó adja hozzá az egyedeket az alosztályhoz."),
("Mi a kategória (union type) az EER modellben?",
 ["Különböző szuperosztályok uniójaként létrejövő gyűjtőfogalom", "Több szuperosztály metszete", "Egy főosztály egyetlen alosztálya", "Egy többértékű attribútum"],
 "A kategória egyede a szuperosztályok valamelyikének tagja."),
("Miért kell gyakran helyettesítő kulcs a kategóriához?",
 ["Mert a szuperosztályoknak különböző kulcsaik lehetnek", "Mert a kategória nem tárolhat adatot", "Mert az SQL tiltja az elsődleges kulcsot", "Mert a kategória mindig diszjunkt"],
 "Különböző kulcsú szuperosztályok uniójához egységes azonosító kell, ezért vezetünk be helyettesítő kulcsot."),
("Melyik példa kategória?",
 ["TULAJDONOS, ami SZEMÉLY, CÉG vagy BANK uniója", "HALLGATÓ, a SZEMÉLY alosztálya", "ALKALMAZOTT, aminek két attribútuma van", "OSZTÁLY, ami egy kapcsolat"],
 "A TULAJDONOS különböző típusú egyedeket fog össze, ez tipikus kategória."),
("Mi a megosztott alosztály?",
 ["Olyan alosztály, amelynek több főosztálya van (többszörös öröklés)", "Olyan alosztály, amelynek nincs főosztálya", "Egy törölt alosztály", "Olyan alosztály, amely csak a kulcsot örökli"],
 "A megosztott alosztály több szülőosztály jellemzőit örökli."),
("Mi a különbség a kategória és a megosztott alosztály között?",
 ["Megosztott alosztály egyede minden szuperosztálynak tagja (metszet); a kategória egyede csak az egyiknek (unió)", "Nincs különbség, a két fogalom azonos", "A kategória metszet, a megosztott alosztály unió", "A kategória csak egy szülőosztályú lehet"],
 "Metszet és unió: ez a lényegi különbség a két fogalom között."),
("Milyen lehet a kategória tagsága a szuperosztályokhoz képest?",
 ["Teljes vagy részleges", "Csak teljes", "Csak diszjunkt", "Csak attribútum-definiált"],
 "A kategória lehet teljes (az unió összes egyede) vagy részleges (csak egy részük)."),
("Hány fő stratégia létezik az EER-modell relációs leképzésére?",
 ["Négy", "Kettő", "Három", "Öt"],
 "Négy: főosztály + alosztály táblák; csak alosztály táblák; egy tábla típusattribútummal; egy tábla tagságjelzőkkel."),
("Mit jelent az 1. stratégia?",
 ["Külön tábla a főosztálynak és külön tábla minden alosztálynak", "Csak az alosztályok kapnak táblát", "Mindent egyetlen táblába teszünk típusattribútummal", "Mindent egyetlen táblába teszünk tagságjelzőkkel"],
 "Az alosztály táblája a főosztály kulcsát kapja (elsődleges és idegen kulcsként)."),
("Mit jelent a 2. stratégia?",
 ["Csak az alosztályok kapnak táblát, a főosztály attribútumai mindegyikben szerepelnek", "A főosztály külön táblát kap", "Egy tábla típusattribútummal", "Egy tábla több logikai jelzővel"],
 "A főosztály nem kap táblát, ezért teljes és diszjunkt specializációnál alkalmazható jól."),
("Mit jelent a 3. stratégia?",
 ["Egyetlen tábla, egy típusattribútummal, amely megmondja az egyed alosztályát", "Minden alosztály külön tábla", "Csak a főosztály táblája marad meg", "Egyetlen tábla több tagságjelzővel"],
 "Egy típusattribútum egy értéket tárol, ezért diszjunkt alosztályokra való."),
("Mit jelent a 4. stratégia?",
 ["Egyetlen tábla, amelyben több tagságjelző (logikai) attribútum mutatja az alosztály-tagságot", "Minden alosztály külön tábla", "Egyetlen tábla egy típusattribútummal", "A főosztály törlése"],
 "Minden alosztályhoz tartozik egy jelző, így egy egyed több alosztályban is szerepelhet."),
("Melyik leképezés kezeli egyetlen táblában az átfedő alosztályokat?",
 ["Egyetlen tábla több tagságjelzővel", "Egyetlen tábla egyetlen típusattribútummal", "Csak az alosztályok táblái", "Átfedő alosztály nem képezhető le"],
 "Egy típusattribútum csak egy értéket vehet fel, a több jelző viszont egyszerre több tagságot is jelezhet."),
("Mi az egyetlen táblás leképezések jellemző hátránya?",
 ["Sok NULL érték keletkezik az alosztály-specifikus attribútumoknál", "Nem lehet benne elsődleges kulcs", "Minden lekérdezés lassabb három nagyságrenddel", "Nem tárolható benne a főosztály adata"],
 "Az alosztály-specifikus oszlopok azoknál az egyedeknél maradnak üresek, amelyek nem tartoznak az adott alosztályba."),
("Mit jelöl a specializációs körben a d betű az EER diagramon?",
 ["A diszjunkt (disjoint) megkötést", "Az attribútum-definiált alosztályt", "A törölt egyedet", "A kapcsolat kardinalitását"],
 "A kör d betűje diszjunkt, az o betű átfedő (overlapping) specializációt jelent."),
("Mit jelöl a főosztály és a kör közötti dupla vonal?",
 ["A teljes specializációt", "A részleges specializációt", "A gyenge egyedtípust", "A többértékű attribútumot"],
 "Dupla vonal: teljes, egyszeres vonal: részleges specializáció."),
("Melyik stratégia működik minden specializációra (teljes/részleges, diszjunkt/átfedő)?",
 ["Az 1. stratégia: főosztálytábla és külön alosztálytáblák", "A 2. stratégia: csak alosztálytáblák", "A 3. stratégia: egy tábla típusattribútummal", "Egyik sem"],
 "Az 1. stratégia a legáltalánosabb, mert minden egyed szerepel a főosztály táblájában, az alosztályokat pedig külön kezeli."),
("Milyen saját jellemzői lehetnek az alosztálynak?",
 ["Saját (lokális) attribútumai és saját kapcsolatai is lehetnek", "Csak az örökölt attribútumai lehetnek", "Nem vehet részt kapcsolatban", "Csak többértékű attribútumai lehetnek"],
 "Az alosztály a főosztály jellemzői mellett saját attribútumokkal és kapcsolatokkal is rendelkezhet."),
]

rnd = random.Random(2024)
data = []
for q, opts, why in Q:
    order = list(range(4)); rnd.shuffle(order)
    data.append({"q": q, "o": [opts[i] for i in order], "a": order.index(0), "e": why})
assert len(data) == 30

HTML = r"""<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>EER kvíz – 30 kérdés</title>
<meta name="claude:search" content="Magyar nyelvű, 30 kérdéses feleletválasztós kvíz az Enhanced Entity-Relationship (EER) adatmodellről: specializáció, generalizáció, kategória, megosztott alosztály és relációs leképzés. Egyenként válaszolsz A–D között, azonnali magyarázatot és végén pontszámot kapsz. Adatbázis-tanuláshoz készült vizsgafelkészítő.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
<style>
:root{--bg:#e9eef3;--grid:#d3dce5;--ink:#142238;--mut:#52617a;--card:#fbfcfd;--line:#142238;--ok:#0d7a5f;--okbg:#d9f1e8;--bad:#b7391f;--badbg:#f8dfd8;--hi:#f0c04a;
box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f1826;--grid:#192639;--ink:#e6edf6;--mut:#9aabc3;--card:#16233a;--line:#9fb4d1;--ok:#58d3ac;--okbg:#12372f;--bad:#ff8f77;--badbg:#40201a;--hi:#e0b33c;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0f1826;--grid:#192639;--ink:#e6edf6;--mut:#9aabc3;--card:#16233a;--line:#9fb4d1;--ok:#58d3ac;--okbg:#12372f;--bad:#ff8f77;--badbg:#40201a;--hi:#e0b33c;color-scheme:dark}
*{box-sizing:border-box}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
body{margin:0;min-height:100vh;background-color:var(--bg);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:28px 28px;color:var(--ink);font:400 18px/1.55 "Source Serif 4",Georgia,serif}
main{max-width:720px;margin:0 auto;padding:28px 18px 60px}
h1,h2,.btn,.letter,.meta{font-family:"Bricolage Grotesque","Segoe UI",system-ui,sans-serif}
h1{font-size:clamp(34px,7vw,52px);line-height:1.05;margin:18px 0 12px;font-weight:700;letter-spacing:-.02em}
h2{font-size:clamp(21px,4.4vw,27px);line-height:1.25;margin:0 0 20px;font-weight:500}
p{margin:0 0 14px}
.card{background:var(--card);border:2px solid var(--line);border-radius:4px;padding:22px;box-shadow:6px 6px 0 var(--line)}
.diagram{width:100%;max-width:440px;display:block;margin:0 0 6px}
.diagram *{vector-effect:non-scaling-stroke}
.diagram text{font:600 13px "Bricolage Grotesque",system-ui,sans-serif;fill:var(--ink)}
.diagram .b{fill:var(--card);stroke:var(--line);stroke-width:2}
.diagram .l{stroke:var(--line);stroke-width:2;fill:none}
.btn{appearance:none;border:2px solid var(--line);background:var(--hi);color:#142238;font-weight:700;font-size:17px;padding:11px 22px;border-radius:4px;cursor:pointer;box-shadow:3px 3px 0 var(--line);transition:transform .08s,box-shadow .08s}
.btn:active{transform:translate(3px,3px);box-shadow:0 0 0 var(--line)}
.btn.ghost{background:var(--card);color:var(--ink)}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.meta{display:flex;justify-content:space-between;align-items:center;font-size:15px;color:var(--mut);margin-bottom:8px}
.bar{height:10px;border:2px solid var(--line);background:var(--card);border-radius:2px;margin-bottom:20px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--hi);width:0;transition:width .3s}
.opts{display:grid;gap:10px;margin:0 0 18px;padding:0;list-style:none}
.opt{display:flex;gap:14px;align-items:flex-start;width:100%;text-align:left;font:inherit;color:inherit;background:var(--card);border:2px solid var(--line);border-radius:4px;padding:12px 14px;cursor:pointer}
.opt:hover:not(:disabled){background:var(--grid)}
.letter{flex:none;width:30px;height:30px;border:2px solid var(--line);border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:15px;background:var(--card);color:var(--ink)}
.opt.ok{background:var(--okbg);border-color:var(--ok)}.opt.ok .letter{background:var(--ok);border-color:var(--ok);color:var(--card)}
.opt.bad{background:var(--badbg);border-color:var(--bad)}.opt.bad .letter{background:var(--bad);border-color:var(--bad);color:var(--card)}
.opt:disabled{cursor:default;color:inherit}
.why{border-left:5px solid var(--hi);padding:4px 0 4px 14px;margin-bottom:18px;color:var(--ink)}
.row{display:flex;gap:12px;flex-wrap:wrap}
.score{font:700 clamp(54px,14vw,90px)/1 "Bricolage Grotesque",sans-serif;margin:6px 0}
.rev{margin:18px 0 0;padding:0;list-style:none;display:grid;gap:10px}
.rev li{border:2px solid var(--line);border-radius:4px;padding:10px 14px;background:var(--card);font-size:16px}
.rev b{color:var(--ok)}
[hidden]{display:none!important}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<main>
<section id="start" class="card">
 <svg class="diagram" viewBox="0 0 440 190" role="img" aria-label="EER diagram: SZEMÉLY főosztály, két alosztály">
  <rect class="b" x="150" y="8" width="140" height="42"/><text x="220" y="34" text-anchor="middle">SZEMÉLY</text>
  <line class="l" x1="220" y1="50" x2="220" y2="86"/><circle class="b" cx="220" cy="104" r="18"/><text x="220" y="109" text-anchor="middle">d</text>
  <path class="l" d="M202 104 L100 104 L100 150 M238 104 L340 104 L340 150"/>
  <rect class="b" x="40" y="150" width="120" height="34"/><text x="100" y="172" text-anchor="middle">HALLGATÓ</text>
  <rect class="b" x="280" y="150" width="120" height="34"/><text x="340" y="172" text-anchor="middle">OKTATÓ</text>
 </svg>
 <h1>EER kvíz</h1>
 <p>30 feleletválasztós kérdés az Enhanced Entity-Relationship modellről: specializáció, kategória, megosztott alosztály és a relációs leképzés négy stratégiája.</p>
 <p>Minden válasz után azonnal látod a magyarázatot. A kérdések és a válaszlehetőségek sorrendje minden indításnál változik.</p>
 <div class="row"><button class="btn" id="go">Kvíz indítása</button></div>
</section>

<section id="quiz" hidden>
 <div class="meta"><span id="cnt"></span><span id="pts"></span></div>
 <div class="bar"><i id="fill"></i></div>
 <div class="card">
  <h2 id="q"></h2>
  <ul class="opts" id="opts"></ul>
  <div class="why" id="why" hidden></div>
  <div class="row"><button class="btn" id="next" hidden>Következő kérdés</button></div>
 </div>
 <p class="meta" style="margin-top:14px">Billentyűk: A, B, C, D a válaszhoz, Enter a továbblépéshez.</p>
</section>

<section id="end" class="card" hidden>
 <h2>Eredményed</h2>
 <div class="score" id="sc"></div>
 <p id="msg"></p>
 <div class="row"><button class="btn" id="again">Új kör</button><button class="btn ghost" id="tog">Hibák áttekintése</button></div>
 <ul class="rev" id="rev" hidden></ul>
</section>
</main>
<script>
const DATA=__DATA__;
const $=id=>document.getElementById(id);
const L=["A","B","C","D"];
let qs,i,score,locked,wrong;
const shuffle=a=>{for(let k=a.length-1;k>0;k--){const j=Math.floor(Math.random()*(k+1));[a[k],a[j]]=[a[j],a[k]]}return a};
function start(){
  qs=shuffle(DATA.map(d=>{const o=shuffle(d.o.map((t,n)=>({t,c:n===d.a})));return{q:d.q,e:d.e,o}}));
  i=0;score=0;wrong=[];
  $("start").hidden=true;$("end").hidden=true;$("quiz").hidden=false;show();
}
function show(){
  const d=qs[i];locked=false;
  $("cnt").textContent=`${i+1}. kérdés / ${qs.length}`;
  $("pts").textContent=`Pontszám: ${score}`;
  $("fill").style.width=(i/qs.length*100)+"%";
  $("q").textContent=d.q;
  $("why").hidden=true;$("next").hidden=true;
  const ul=$("opts");ul.innerHTML="";
  d.o.forEach((o,n)=>{
    const li=document.createElement("li"),b=document.createElement("button");
    b.className="opt";b.type="button";
    b.innerHTML=`<span class="letter">${L[n]}</span><span></span>`;
    b.lastChild.textContent=o.t;
    b.onclick=()=>pick(n);
    li.appendChild(b);ul.appendChild(li);
  });
}
function pick(n){
  if(locked)return;locked=true;
  const d=qs[i],btns=[...document.querySelectorAll(".opt")];
  btns.forEach((b,k)=>{b.disabled=true;if(d.o[k].c)b.classList.add("ok");});
  if(d.o[n].c){score++}else{btns[n].classList.add("bad");wrong.push({q:d.q,a:d.o.find(o=>o.c).t,e:d.e})}
  $("pts").textContent=`Pontszám: ${score}`;
  $("why").textContent=(d.o[n].c?"Helyes. ":"Nem talált. ")+d.e;
  $("why").hidden=false;
  $("next").textContent=i===qs.length-1?"Eredmény megtekintése":"Következő kérdés";
  $("next").hidden=false;$("next").focus();
}
function next(){
  if(i<qs.length-1){i++;show();return}
  $("fill").style.width="100%";
  $("quiz").hidden=true;$("end").hidden=false;
  $("sc").textContent=`${score} / ${qs.length}`;
  const p=score/qs.length;
  $("msg").textContent=p>=.9?"Kiváló, az EER fogalmakat biztosan tudod.":p>=.7?"Jó eredmény. A hibás kérdéseket érdemes még átnézni.":p>=.5?"Közepes. Ismételd át a specializáció és a leképzés részt.":"Még sok a bizonytalan pont. Olvasd át újra a jegyzetet, aztán próbáld újra.";
  const r=$("rev");r.hidden=true;r.innerHTML="";
  wrong.forEach(w=>{const li=document.createElement("li");
    li.innerHTML="<strong></strong><br>Helyes válasz: <b></b><br><span></span>";
    li.querySelector("strong").textContent=w.q;li.querySelector("b").textContent=w.a;li.querySelector("span").textContent=w.e;r.appendChild(li)});
  $("tog").hidden=!wrong.length;
}
$("go").onclick=start;$("again").onclick=start;$("next").onclick=next;
$("tog").onclick=()=>{$("rev").hidden=!$("rev").hidden};
document.addEventListener("keydown",e=>{
  if($("quiz").hidden)return;
  const k=L.indexOf(e.key.toUpperCase());
  if(k>-1&&e.key.length===1&&!locked)pick(k);
  else if(e.key==="Enter"&&locked&&document.activeElement!==$("next")){e.preventDefault();next()}
});
</script>
</body>
</html>
"""

import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = HERE if os.path.basename(HERE) == "eer-kviz" else os.path.join(HERE, "eer-kviz")
os.makedirs(OUT, exist_ok=True)

css = re.search(r"<style>\n(.*?)</style>", HTML, re.S).group(1)
js = re.search(r"<script>\n(.*?)</script>", HTML, re.S).group(1)
js = js.replace("__DATA__", json.dumps(data, ensure_ascii=False))
page = re.sub(r"<style>.*?</style>", '<link rel="stylesheet" href="style.css">', HTML, flags=re.S)
page = re.sub(r"<script>.*?</script>", '<script src="script.js"></script>', page, flags=re.S)

for name, content in (("index.html", page), ("style.css", css), ("script.js", js)):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
print("Kész:", OUT, "- index.html, style.css, script.js,", len(data), "kérdés")
