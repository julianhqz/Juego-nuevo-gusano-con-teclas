
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import json

st.set_page_config(
    page_title="Gusanito Saber Pro - Biofísica",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

questions = json.loads((Path(__file__).parent / "questions.json").read_text(encoding="utf-8"))["questions"]

st.title("🐍 Gusanito Saber Pro: Biofísica Básica")
st.caption("Serpiente fluida, botones táctiles, flechas del computador, W-A-S-D, lectura inicial de 5 segundos e informe final.")

with st.expander("Configuración rápida", expanded=True):
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        n_questions = st.slider("Número de preguntas", 5, len(questions), min(10, len(questions)))
    with c2:
        seconds_per_question = st.selectbox("Tiempo por pregunta", [60, 90], index=1)
    with c3:
        speed_label = st.selectbox("Velocidad", ["Equilibrada", "Más rápida", "Más lenta"], index=0)
    with c4:
        student_label = st.text_input("Nombre/código", "")

step_ms = {"Más rápida": 145, "Equilibrada": 185, "Más lenta": 235}[speed_label]

payload = {
    "questions": questions,
    "nQuestions": n_questions,
    "secondsPerQuestion": seconds_per_question,
    "stepMs": step_ms,
    "studentLabel": student_label
}

html = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{margin:0;font-family:Inter,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;background:linear-gradient(135deg,#0f172a,#111827 50%,#172554);color:#f8fafc}
.wrapper{width:100%;padding:18px}
.card{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.13);border-radius:24px;padding:18px;box-shadow:0 18px 50px rgba(0,0,0,.25);backdrop-filter:blur(10px)}
.game-shell{display:grid;grid-template-columns:1.05fr .95fr;gap:18px;align-items:start}
@media(max-width:950px){.game-shell{grid-template-columns:1fr}}
.hidden{display:none!important}
.hud{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:12px}
@media(max-width:650px){.hud{grid-template-columns:repeat(2,1fr)}}
.metric{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.13);border-radius:18px;padding:10px;min-height:66px}
.metric span{display:block;font-size:12px;color:#cbd5e1}.metric b{display:block;font-size:23px;margin-top:2px}
.progress-outer{height:12px;background:rgba(255,255,255,.12);border-radius:999px;overflow:hidden;margin-bottom:14px}
.progress-inner{height:100%;width:100%;border-radius:999px;background:linear-gradient(90deg,#22c55e,#facc15,#ef4444);transition:width .18s linear}
.question-title{font-size:15px;color:#a7f3d0;letter-spacing:.02em;margin-bottom:8px;font-weight:800}
.stem{font-size:19px;font-weight:800;line-height:1.32;margin:0 0 12px}
.statement{background:rgba(255,255,255,.07);border-left:4px solid rgba(56,189,248,.8);padding:8px 10px;border-radius:12px;margin:8px 0;color:#e2e8f0;font-size:15px}
.options-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
@media(max-width:650px){.options-grid{grid-template-columns:1fr}}
.option-card{background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:11px;font-size:14px;color:#e5e7eb}
.option-card strong{color:#fbbf24;margin-right:5px}
.canvas-wrap{position:relative;display:flex;justify-content:center;align-items:center}
canvas{width:100%;max-width:620px;aspect-ratio:1/1;background:radial-gradient(circle at 35% 25%,#1e293b,#0f172a 60%);border-radius:28px;border:3px solid rgba(255,255,255,.14);box-shadow:inset 0 0 24px rgba(56,189,248,.14),0 22px 60px rgba(0,0,0,.35)}
.overlay{position:absolute;inset:0;display:none;align-items:center;justify-content:center;text-align:center;padding:18px}
.overlay.show{display:flex}.overlay-box{background:rgba(15,23,42,.9);border:1px solid rgba(255,255,255,.16);padding:24px;border-radius:24px;max-width:520px;box-shadow:0 18px 60px rgba(0,0,0,.38)}
.overlay-box h2{margin:0 0 8px;font-size:28px}.overlay-box p{margin:6px 0;color:#e2e8f0;white-space:pre-line}
.controls{display:grid;grid-template-columns:88px 88px 88px;grid-template-rows:68px 68px 68px;gap:8px;justify-content:center;align-items:center;margin-top:14px;user-select:none}
.ctrl{border:none;border-radius:22px;background:linear-gradient(145deg,#e5e7eb,#cbd5e1);box-shadow:0 8px 0 #94a3b8,0 14px 25px rgba(0,0,0,.24);color:#0f172a;font-size:28px;font-weight:900;cursor:pointer;height:64px;touch-action:manipulation}
.ctrl:active,.ctrl.active{transform:translateY(5px);box-shadow:0 3px 0 #94a3b8,0 8px 18px rgba(0,0,0,.24);background:linear-gradient(145deg,#bbf7d0,#86efac)}
.up{grid-column:2;grid-row:1}.left{grid-column:1;grid-row:2}.down{grid-column:2;grid-row:3}.right{grid-column:3;grid-row:2}
.primary-btn,.secondary-btn{border:none;border-radius:18px;padding:12px 18px;font-size:16px;font-weight:900;cursor:pointer;margin:6px}
.primary-btn{background:linear-gradient(135deg,#22c55e,#16a34a);color:white;box-shadow:0 12px 28px rgba(34,197,94,.3)}
.secondary-btn{background:rgba(255,255,255,.13);color:white;border:1px solid rgba(255,255,255,.14)}
.notice{color:#fde68a;font-size:14px;margin-top:8px}.footer-note{color:#cbd5e1;font-size:13px;margin-top:10px}
.result-table{width:100%;border-collapse:collapse;margin-top:12px;background:white;color:#111827;border-radius:16px;overflow:hidden}
.result-table th,.result-table td{padding:9px;border-bottom:1px solid #e5e7eb;font-size:13px;text-align:left}.result-table th{background:#e5e7eb}
</style>
</head>
<body>
<div class="wrapper">
  <div id="startScreen" class="card">
    <h2 style="margin-top:0">🐍 Gusanito Saber Pro: Biofísica Básica</h2>
    <p>Lee la pregunta, espera los 5 segundos iniciales y luego mueve el gusanito para comer la opción correcta.</p>
    <p class="notice">Funciona con flechas del computador, W-A-S-D y botones táctiles. Si chocas, te quedas quieto, se acaba el tiempo o comes una opción incorrecta, esa pregunta queda en cero.</p>
    <button class="primary-btn" onclick="startGame()">Iniciar intento</button>
  </div>

  <div id="gameScreen" class="game-shell hidden">
    <section class="card">
      <div class="hud">
        <div class="metric"><span>Pregunta</span><b id="qCounter">1/10</b></div>
        <div class="metric"><span>Tiempo</span><b id="timeLeft">90s</b></div>
        <div class="metric"><span>Puntaje</span><b id="scoreBox">0</b></div>
        <div class="metric"><span>Estado</span><b id="stateBox">Lectura</b></div>
      </div>
      <div class="progress-outer"><div class="progress-inner" id="progressBar"></div></div>
      <div class="question-title" id="topicBox"></div>
      <p class="stem" id="stemBox"></p>
      <div id="statementsBox"></div>
      <div class="options-grid" id="optionsBox"></div>
    </section>

    <section class="card">
      <div class="canvas-wrap">
        <canvas id="gameCanvas" width="640" height="640" tabindex="0"></canvas>
        <div id="overlay" class="overlay">
          <div class="overlay-box">
            <h2 id="overlayTitle">Lectura inicial</h2>
            <p id="overlayText">Tienes 5 segundos para leer antes de que el gusanito empiece.</p>
            <button id="nextBtn" class="primary-btn hidden" onclick="nextQuestion()">Siguiente pregunta</button>
          </div>
        </div>
      </div>
      <div class="controls">
        <button class="ctrl up" data-dir="UP">▲</button>
        <button class="ctrl left" data-dir="LEFT">◀</button>
        <button class="ctrl down" data-dir="DOWN">▼</button>
        <button class="ctrl right" data-dir="RIGHT">▶</button>
      </div>
      <p class="footer-note">En computador: flechas o W-A-S-D. En celular/tablet: botones táctiles. Los botones responden al toque inicial para reducir retraso.</p>
    </section>
  </div>

  <div id="finalScreen" class="card hidden">
    <h2>Informe final</h2>
    <div id="finalSummary"></div>
    <button class="primary-btn" onclick="downloadReport()">Descargar informe</button>
    <button class="secondary-btn" onclick="location.reload()">Nuevo intento</button>
    <div id="reportTable"></div>
  </div>
</div>

<script>
const CONFIG = __PAYLOAD__;

let selectedQuestions = [], currentIndex = 0, score = 0, answers = [];
let canvas = document.getElementById("gameCanvas");
let ctx = canvas.getContext("2d");
let grid = 18, cell = canvas.width / grid;
let snake = [], direction = "RIGHT", nextDirection = "RIGHT", foods = {};
let lastStep = 0, running = false, reading = true, roundResolved = false;
let activeStart = 0, lastInput = 0, animationId = null;
const readSeconds = 5;
const inactivityLimitMs = 7500;

function shuffle(arr){const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function escapeHtml(text){return String(text).replace(/[&<>"']/g,m=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[m]));}

function startGame(){
  selectedQuestions = shuffle(CONFIG.questions).slice(0, CONFIG.nQuestions);
  currentIndex = 0; score = 0; answers = [];
  document.getElementById("startScreen").classList.add("hidden");
  document.getElementById("finalScreen").classList.add("hidden");
  document.getElementById("gameScreen").classList.remove("hidden");
  canvas.focus();
  startRound();
}

function currentQuestion(){return selectedQuestions[currentIndex];}

function startRound(){
  const mid = Math.floor(grid/2);
  snake = [{x:mid,y:mid},{x:mid-1,y:mid},{x:mid-2,y:mid}];
  direction = "RIGHT"; nextDirection = "RIGHT"; foods = {};
  lastStep = 0; running = false; reading = true; roundResolved = false;
  activeStart = Date.now() + readSeconds * 1000;
  lastInput = Date.now();
  placeFoods(); renderQuestion();
  showOverlay("Lectura inicial", "Tienes 5 segundos para leer la pregunta. El gusanito empezará después.", false);
  document.getElementById("stateBox").innerText = "Lectura";
  if(animationId) cancelAnimationFrame(animationId);
  animationId = requestAnimationFrame(loop);
}

function renderQuestion(){
  const q=currentQuestion();
  document.getElementById("qCounter").innerText = `${currentIndex+1}/${selectedQuestions.length}`;
  document.getElementById("scoreBox").innerText = String(score);
  document.getElementById("topicBox").innerText = `${q.topic} · Dificultad ${q.difficulty}`;
  document.getElementById("stemBox").innerText = q.stem;
  const stBox=document.getElementById("statementsBox"); stBox.innerHTML="";
  (q.statements||[]).forEach((s,i)=>{const div=document.createElement("div");div.className="statement";div.textContent=`${i+1}. ${s}`;stBox.appendChild(div);});
  const opBox=document.getElementById("optionsBox"); opBox.innerHTML="";
  Object.entries(q.options).forEach(([k,v])=>{const div=document.createElement("div");div.className="option-card";div.innerHTML=`<strong>${k}.</strong> ${escapeHtml(v)}`;opBox.appendChild(div);});
}

function randInt(min,max){return Math.floor(Math.random()*(max-min+1))+min;}
function placeFoods(){
  const zones={A:[1,1,Math.floor(grid/2)-1,Math.floor(grid/2)-1],B:[Math.floor(grid/2),1,grid-2,Math.floor(grid/2)-1],C:[1,Math.floor(grid/2),Math.floor(grid/2)-1,grid-2],D:[Math.floor(grid/2),Math.floor(grid/2),grid-2,grid-2]};
  const occupied=new Set(snake.map(p=>`${p.x},${p.y}`));
  ["A","B","C","D"].forEach(label=>{
    for(let i=0;i<200;i++){
      const z=zones[label], x=randInt(z[0],z[2]), y=randInt(z[1],z[3]), key=`${x},${y}`;
      if(!occupied.has(key)){foods[label]={x,y};occupied.add(key);break;}
    }
  });
}

function setDirection(dir){
  const opposite={UP:"DOWN",DOWN:"UP",LEFT:"RIGHT",RIGHT:"LEFT"};
  if(dir && dir!==opposite[direction]){nextDirection=dir;lastInput=Date.now();}
}

function loop(timestamp){
  updateHud(); draw();
  if(!roundResolved){
    const now=Date.now();
    if(reading && now>=activeStart){reading=false;running=true;hideOverlay();document.getElementById("stateBox").innerText="Jugando";lastStep=timestamp;lastInput=Date.now();}
    if(!reading && running){
      if(now-lastInput>inactivityLimitMs){resolveRound(null,"Pregunta perdida por inactividad: el gusanito dejó de moverse.");}
      else if((now-activeStart)/1000>=CONFIG.secondsPerQuestion){resolveRound(null,"Tiempo agotado antes de comer una opción.");}
      else if(timestamp-lastStep>=CONFIG.stepMs){stepSnake();lastStep=timestamp;}
    }
  }
  animationId=requestAnimationFrame(loop);
}

function updateHud(){
  const now=Date.now();
  if(reading){
    const r=Math.max(0,Math.ceil((activeStart-now)/1000));
    document.getElementById("timeLeft").innerText=`Lectura ${r}s`;
    document.getElementById("progressBar").style.width="100%";
    return;
  }
  const elapsed=Math.floor((now-activeStart)/1000);
  const remaining=Math.max(0,CONFIG.secondsPerQuestion-elapsed);
  document.getElementById("timeLeft").innerText=`${remaining}s`;
  document.getElementById("progressBar").style.width=`${(remaining/CONFIG.secondsPerQuestion)*100}%`;
}

function stepSnake(){
  direction=nextDirection;
  const head=snake[0]; let nx=head.x, ny=head.y;
  if(direction==="UP")ny--; if(direction==="DOWN")ny++; if(direction==="LEFT")nx--; if(direction==="RIGHT")nx++;
  if(nx<0||nx>=grid||ny<0||ny>=grid||snake.some(p=>p.x===nx&&p.y===ny)){resolveRound(null,"Choque con pared o consigo mismo.");return;}
  snake.unshift({x:nx,y:ny});
  let eaten=null; Object.entries(foods).forEach(([label,pos])=>{if(pos.x===nx&&pos.y===ny)eaten=label;});
  if(eaten){const q=currentQuestion(); resolveRound(eaten, eaten===q.correct ? "El gusanito comió la opción correcta." : "El gusanito comió una opción incorrecta.");}
  else snake.pop();
}

function resolveRound(chosen,reason){
  if(roundResolved)return; roundResolved=true; running=false;
  const q=currentQuestion(); const correct=chosen===q.correct; const points=correct?(q.points||1):0; score+=points;
  answers.push({number:currentIndex+1,topic:q.topic,difficulty:q.difficulty,question:q.stem,statements:q.statements||[],options:q.options,chosen:chosen||"Sin respuesta",correct:q.correct,isCorrect:correct,points,maxPoints:q.points||1,reason,feedback:q.feedback});
  document.getElementById("scoreBox").innerText=String(score);
  document.getElementById("stateBox").innerText=correct?"Correcta":"Cero";
  showOverlay(correct?"✅ Correcto":"❌ Pregunta en cero", `${reason}\n\nRespuesta correcta: ${q.correct}. ${q.feedback}`, true);
}

function nextQuestion(){if(currentIndex+1>=selectedQuestions.length)finishGame();else{currentIndex++;startRound();}}

function finishGame(){
  if(animationId) cancelAnimationFrame(animationId);
  document.getElementById("gameScreen").classList.add("hidden");
  document.getElementById("finalScreen").classList.remove("hidden");
  const maxScore=answers.reduce((a,b)=>a+b.maxPoints,0);
  const grade=maxScore?((score/maxScore)*5).toFixed(2):"0.00";
  document.getElementById("finalSummary").innerHTML=`<p><strong>Estudiante:</strong> ${escapeHtml(CONFIG.studentLabel||"Sin nombre registrado")}</p><p><strong>Puntaje:</strong> ${score} / ${maxScore}</p><p><strong>Nota:</strong> ${grade} / 5.0</p>`;
  let html=`<table class="result-table"><thead><tr><th>Pregunta</th><th>Tema</th><th>Marcada</th><th>Correcta</th><th>Puntos</th><th>Resultado</th></tr></thead><tbody>`;
  answers.forEach(a=>{html+=`<tr><td>${a.number}</td><td>${escapeHtml(a.topic)}</td><td>${escapeHtml(a.chosen)}</td><td>${a.correct}</td><td>${a.points}/${a.maxPoints}</td><td>${a.isCorrect?"Correcta":"Incorrecta / perdida"}</td></tr>`;});
  html+=`</tbody></table>`; document.getElementById("reportTable").innerHTML=html;
}

function showOverlay(title,text,showNext){document.getElementById("overlayTitle").innerText=title;document.getElementById("overlayText").innerText=text;document.getElementById("overlay").classList.add("show");document.getElementById("nextBtn").classList.toggle("hidden",!showNext);}
function hideOverlay(){document.getElementById("overlay").classList.remove("show");}

function draw(){
  ctx.clearRect(0,0,canvas.width,canvas.height);
  drawBackground(); drawFoods(); drawSnake();
}

function drawBackground(){
  ctx.save();
  const grad=ctx.createRadialGradient(210,150,40,320,320,520);
  grad.addColorStop(0,"#1e3a8a"); grad.addColorStop(.45,"#0f172a"); grad.addColorStop(1,"#020617");
  ctx.fillStyle=grad; roundRect(ctx,0,0,canvas.width,canvas.height,28); ctx.fill();
  ctx.globalAlpha=.08; ctx.strokeStyle="#93c5fd"; ctx.lineWidth=1;
  for(let i=1;i<grid;i++){const p=i*cell;ctx.beginPath();ctx.moveTo(p,14);ctx.lineTo(p,canvas.height-14);ctx.stroke();ctx.beginPath();ctx.moveTo(14,p);ctx.lineTo(canvas.width-14,p);ctx.stroke();}
  ctx.restore();
}

function drawFoods(){
  Object.entries(foods).forEach(([label,pos])=>{
    const cx=pos.x*cell+cell/2, cy=pos.y*cell+cell/2;
    ctx.save(); ctx.shadowColor="#fbbf24"; ctx.shadowBlur=18; ctx.fillStyle="#f59e0b";
    ctx.beginPath(); ctx.arc(cx,cy,cell*.38,0,Math.PI*2); ctx.fill();
    ctx.shadowBlur=0; ctx.fillStyle="#111827"; ctx.font="900 24px Arial"; ctx.textAlign="center"; ctx.textBaseline="middle"; ctx.fillText(label,cx,cy+1); ctx.restore();
  });
}

function drawSnake(){
  for(let i=snake.length-1;i>=0;i--){
    const p=snake[i], cx=p.x*cell+cell/2, cy=p.y*cell+cell/2;
    const radius=i===0?cell*.44:cell*(.38-Math.min(i,10)*.006);
    ctx.save(); ctx.shadowColor=i===0?"#86efac":"#22c55e"; ctx.shadowBlur=i===0?14:6;
    const g=ctx.createRadialGradient(cx-5,cy-5,2,cx,cy,radius);
    g.addColorStop(0,i===0?"#bbf7d0":"#86efac"); g.addColorStop(1,i===0?"#16a34a":"#15803d");
    ctx.fillStyle=g; ctx.beginPath(); ctx.arc(cx,cy,radius,0,Math.PI*2); ctx.fill();
    if(i===0)drawSnakeFace(cx,cy);
    ctx.restore();
  }
}

function drawSnakeFace(cx,cy){
  let ex1=cx-8,ey1=cy-7,ex2=cx+8,ey2=cy-7;
  if(direction==="LEFT"){ex1=cx-7;ey1=cy-8;ex2=cx-7;ey2=cy+8;}
  if(direction==="RIGHT"){ex1=cx+7;ey1=cy-8;ex2=cx+7;ey2=cy+8;}
  if(direction==="DOWN"){ex1=cx-8;ey1=cy+7;ex2=cx+8;ey2=cy+7;}
  ctx.fillStyle="#052e16"; ctx.beginPath(); ctx.arc(ex1,ey1,3.2,0,Math.PI*2); ctx.fill(); ctx.beginPath(); ctx.arc(ex2,ey2,3.2,0,Math.PI*2); ctx.fill();
  ctx.strokeStyle="#dcfce7"; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(cx,cy+3,8,.15*Math.PI,.85*Math.PI); ctx.stroke();
}

function roundRect(ctx,x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+w,y,x+w,y+h,r);ctx.arcTo(x+w,y+h,x,y+h,r);ctx.arcTo(x,y+h,x,y,r);ctx.arcTo(x,y,x+w,y,r);ctx.closePath();}

function downloadReport(){
  const maxScore=answers.reduce((a,b)=>a+b.maxPoints,0);
  const grade=maxScore?((score/maxScore)*5).toFixed(2):"0.00";
  let content=`INFORME DE RESULTADOS - GUSANITO SABER PRO BIOFÍSICA\n\n`;
  content+=`Estudiante: ${CONFIG.studentLabel||"Sin nombre registrado"}\n`;
  content+=`Puntaje: ${score} / ${maxScore}\n`;
  content+=`Nota: ${grade} / 5.0\n\n`;
  answers.forEach(a=>{
    content+=`PREGUNTA ${a.number} - ${a.topic}\n`;
    content+=`Resultado: ${a.isCorrect?"Correcta":"Incorrecta / perdida"}\n`;
    content+=`Respuesta marcada: ${a.chosen}\n`;
    content+=`Respuesta correcta: ${a.correct}\n`;
    content+=`Puntos: ${a.points}/${a.maxPoints}\n`;
    content+=`Motivo: ${a.reason}\n`;
    content+=`Retroalimentación: ${a.feedback}\n\n`;
  });
  const blob=new Blob([content],{type:"text/plain;charset=utf-8"});
  const url=URL.createObjectURL(blob);
  const a=document.createElement("a");
  a.href=url; a.download="informe_gusanito_biofisica.txt"; a.click();
  URL.revokeObjectURL(url);
}

// Teclado: flechas y W-A-S-D. Evita scroll con flechas.
window.addEventListener("keydown", function(e){
  const k=e.key;
  const map={ArrowUp:"UP",ArrowDown:"DOWN",ArrowLeft:"LEFT",ArrowRight:"RIGHT",w:"UP",W:"UP",s:"DOWN",S:"DOWN",a:"LEFT",A:"LEFT",d:"RIGHT",D:"RIGHT"};
  if(map[k]){
    e.preventDefault();
    setDirection(map[k]);
    flashButton(map[k]);
  }
}, {passive:false});

// Botones táctiles: pointerdown responde más rápido que click.
document.querySelectorAll(".ctrl").forEach(btn=>{
  const dir=btn.dataset.dir;
  const activate=(e)=>{e.preventDefault();setDirection(dir);btn.classList.add("active");setTimeout(()=>btn.classList.remove("active"),110);canvas.focus();};
  btn.addEventListener("pointerdown",activate,{passive:false});
  btn.addEventListener("click",activate,{passive:false});
});

function flashButton(dir){
  const btn=document.querySelector(`.ctrl[data-dir="${dir}"]`);
  if(btn){btn.classList.add("active");setTimeout(()=>btn.classList.remove("active"),110);}
}
</script>
</body>
</html>
"""

html = html.replace("__PAYLOAD__", json.dumps(payload, ensure_ascii=False))
components.html(html, height=1180, scrolling=True)
