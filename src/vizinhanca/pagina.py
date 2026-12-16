
PAGINA = """<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 220 — Vizinhança Conectada</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#ccfbf1;min-height:100vh;
background:radial-gradient(900px 520px at 10% -10%,#115e59,transparent),radial-gradient(800px 460px at 100% 0,#164e63,transparent),#06231f}
header{display:flex;gap:16px;align-items:center;padding:22px 32px;flex-wrap:wrap}
.logo{width:52px;height:52px;border-radius:16px;background:linear-gradient(135deg,#2dd4bf,#a3e635);display:grid;place-items:center;font-weight:900;color:#06231f}
h1{margin:0;font-size:27px}.sub{color:#5eead4}
nav{margin-left:auto;display:flex;gap:8px}.pill{padding:8px 16px;border-radius:999px;background:rgba(45,212,191,.12);border:1px solid rgba(45,212,191,.35);color:#99f6e4}
.pill.on{background:#2dd4bf;color:#06231f;font-weight:800}
main{display:grid;grid-template-columns:400px 1fr;gap:20px;padding:6px 32px 32px}
@media(max-width:900px){main{grid-template-columns:1fr}}
.card{background:rgba(10,54,48,.62);backdrop-filter:blur(14px);border:1px solid rgba(45,212,191,.3);border-radius:26px;padding:24px}
h2{margin:0 0 14px;font-size:17px;color:#5eead4;letter-spacing:.08em;text-transform:uppercase}
.grade{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.quadra{aspect-ratio:1;border-radius:14px;background:rgba(45,212,191,.08);border:1px dashed rgba(45,212,191,.35);
display:grid;place-items:center;text-align:center;color:#5eead4;font-size:13px;padding:4px}
.quadra.ativa{background:linear-gradient(150deg,rgba(45,212,191,.5),rgba(163,230,53,.35));color:#ecfdf5;font-weight:800;border-style:solid}
.quadra b{display:block;font-size:24px}
.big{font-size:46px;font-weight:900}.det{color:#99f6e4;line-height:1.55}
.colunas{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:700px){.colunas{grid-template-columns:1fr}}
.item{padding:13px 0;border-bottom:1px dashed rgba(45,212,191,.3)}
.cat{display:inline-block;padding:2px 11px;border-radius:999px;font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.06em}
.pedido .cat{background:#fbbf24;color:#451a03}.oferta .cat{background:#2dd4bf;color:#06231f}
.match{background:rgba(163,230,53,.12);border:1px solid rgba(163,230,53,.4);border-radius:16px;padding:13px 16px;margin-bottom:10px}
</style></head><body>
<header><div class="logo">220</div><div><h1>Vizinhança Conectada</h1><div class="sub" id="bairro">comunicação e ajuda mútua entre vizinhos</div></div>
<nav><span class="pill on">Mural</span><span class="pill">Mapa</span><span class="pill">Matches</span></nav></header>
<main>
<section class="card"><h2>Mapa do quarteirão</h2><div class="grade" id="grade"></div>
<p class="det">Cada célula é uma quadra; o número é quantos pedidos e ofertas moram nela.</p>
<div class="big" id="nmatches">—</div><div class="det">matches de ajuda mútua encontrados</div></section>
<section>
<div class="card" style="margin-bottom:16px"><h2>Matches</h2><div id="matches"></div></div>
<div class="colunas">
<div class="card"><h2>Pedidos</h2><div id="pedidos"></div></div>
<div class="card"><h2>Ofertas</h2><div id="ofertas"></div></div>
</div></section></main>
<script>
function item(i){return '<div class="item '+i.tipo+'"><span class="cat">'+i.categoria+'</span> <b>'+i.nome+'</b> · '+i.quadra+
 (i.tipo==='pedido'?' · urgência '+i.urgencia:'')+'<div class="det">'+i.descricao+'</div></div>'}
fetch('/api/demo').then(r=>r.json()).then(d=>{
 document.getElementById('bairro').textContent=d.bairro+' · comunicação e ajuda mútua entre vizinhos';
 document.getElementById('nmatches').textContent=d.matches.length;
 let grade='';
 for(let q=1;q<=16;q++){const n=d.quadras['Q'+q]||0;
  grade+='<div class="quadra'+(n?' ativa':'')+'"><span>Q'+q+(n?'<b>'+n+'</b>':'')+'</span></div>'}
 document.getElementById('grade').innerHTML=grade;
 document.getElementById('matches').innerHTML=d.matches.map(m=>
  '<div class="match"><b>'+m.pedido.nome+'</b> ('+m.pedido.quadra+') pede '+m.pedido.categoria+
  ' → <b>'+m.oferta.nome+'</b> ('+m.oferta.quadra+') oferece “'+m.oferta.descricao+'” · '+m.pontos+' pontos</div>').join('')+
  (d.sem_match.length?'<p class="det">Ainda sem par: '+d.sem_match.map(p=>p.nome+' ('+p.categoria+')').join(', ')+'.</p>':'');
 document.getElementById('pedidos').innerHTML=d.pedidos.map(item).join('');
 document.getElementById('ofertas').innerHTML=d.ofertas.map(item).join('');
});
</script></body></html>"""
