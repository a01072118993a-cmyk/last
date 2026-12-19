import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="ROAD TO PRO 3D", page_icon="🎯", layout="wide", initial_sidebar_state="collapsed")

st.markdown('''<style>
.stApp { background:#0b111b; color:#e7f8ff; }
[data-testid="stHeader"] { background:transparent; }
.block-container {padding-top:2rem;padding-bottom:1rem;}
h1 {color:#bdefff!important;}
</style>''',unsafe_allow_html=True)
st.title("ROAD TO PRO 3D")
st.caption("FPS CAREER SIMULATOR | 프로게이머 성장 시뮬레이션")

# 모든 HTML, CSS, JavaScript가 이 파일에 포함되어 있습니다.
# training 폴더나 declare_component()가 필요하지 않습니다.
GAME_HTML = r'''
<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Road to Pro 3D Training</title><style>*{box-sizing:border-box}html,body{margin:0;background:#0b111b;color:#e4f8fc;font-family:Arial,'Malgun Gothic',sans-serif}#game{border:1px solid #365363;border-radius:9px;overflow:hidden;max-width:1200px;margin:0 auto;background:#121f2a}#top,footer{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 16px}#top{border-bottom:1px solid #365363}.brand{font-weight:900;letter-spacing:3px;color:#5df2f1;font-size:19px}.sub{font-size:10px;margin-left:7px;letter-spacing:1px;color:#9db1c1}#stages{display:flex;gap:5px}.step{font-size:11px;color:#9aafb9;padding:6px 9px;border:1px solid #344c5a;border-radius:3px}.step.active{border-color:#65f0f4;color:#65f0f4;background:#133b47}.step.done{color:#a9f2ce}.step.done:before{content:'✓ ' }#clock{font-variant-numeric:tabular-nums;font-weight:700;color:#75ecf6;font-size:17px}#viewport{height:478px;position:relative;overflow:hidden;background:#101b25}#scene{width:100%;height:100%;display:block;outline:none;touch-action:none;cursor:crosshair}#hud{position:absolute;top:14px;left:14px;right:14px;display:flex;justify-content:space-between;gap:8px;pointer-events:none}.tag{background:#10222cdd;border:1px solid #447480;color:#bdeef3;font-size:12px;padding:10px 12px;font-weight:bold;letter-spacing:.5px}.tag b{color:white;margin-left:6px;letter-spacing:0}#instruction{position:absolute;top:68px;left:50%;transform:translateX(-50%);padding:7px 12px;border-radius:4px;background:#0b1724cd;color:#c6eff2;text-align:center;font-size:13px;max-width:90%;pointer-events:none}#crosshair{position:absolute;left:50%;top:50%;width:30px;height:30px;transform:translate(-50%,-50%);pointer-events:none;display:none}#crosshair i,#crosshair em{position:absolute;display:block;background:#e8feff;box-shadow:0 0 2px #08131d}#crosshair i:nth-child(1){top:1px;left:14px;width:2px;height:8px}#crosshair i:nth-child(2){bottom:1px;left:14px;width:2px;height:8px}#crosshair i:nth-child(3){top:14px;left:1px;height:2px;width:8px}#crosshair i:nth-child(4){top:14px;right:1px;height:2px;width:8px}#crosshair em{width:2px;height:2px;left:14px;top:14px}#hitmarker{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-size:60px;line-height:1;font-weight:bold;pointer-events:none;opacity:0;color:#69f7ef;text-shadow:0 0 3px #111}#banner{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:min(80%,450px);padding:24px;text-align:center;border:1px solid #62ddec;background:#0d1e2eeb;box-shadow:0 10px 40px #0008;pointer-events:none;z-index:3}#banner small,#banner strong,#banner span{display:block}#banner small{color:#64e2ec;letter-spacing:3px;font-size:12px}#banner strong{font-size:31px;margin:13px 0;color:white}#banner span{font-size:14px;color:#bbd8e0;line-height:1.5}.hidden{display:none!important}#startLayer{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#091421cb;z-index:5;padding:16px}.panel{width:min(490px,100%);padding:24px;text-align:center;border:1px solid #4f8391;background:#0e1c29ee;box-shadow:0 10px 60px #0008}.kicker{font-size:11px;letter-spacing:3px;color:#58d8e6}.panel h1{font-size:clamp(22px,5vw,37px);margin:13px 0}.panel p{font-size:14px;color:#bdd5e1;line-height:1.5}.control{font-size:12px;color:#a5ccd5;line-height:1.5;margin:7px 0}button{font-family:inherit;background:#41cddd;color:#081722;font-weight:900;font-size:16px;border:0;border-radius:4px;padding:13px 30px;margin-top:11px;cursor:pointer}button:hover{background:#93f6ff}button:disabled{opacity:.5;cursor:not-allowed}#error{color:#ff9a90;margin:6px 0 0}#bottom{position:absolute;bottom:13px;left:14px;right:14px;display:flex;justify-content:space-between;pointer-events:none;font-size:12px;color:#c7f7f7;text-shadow:0 1px 4px #000}#ammo{font-weight:900;letter-spacing:2px}footer{font-size:11px;color:#b8c9d4;flex-wrap:wrap;border-top:1px solid #365363}.legend{display:flex;align-items:center;gap:6px}.legend i{height:10px;width:10px;display:inline-block;border-radius:2px;margin-left:5px}.legend .red{background:#ff695c}.legend .blue{background:#4da5f8}.legend .green{background:#36e096}#scoreboard{font-weight:bold;color:#78e5ef}@media(max-width:650px){.sub{display:none}#top{padding:10px 8px;gap:5px}.step{font-size:10px;padding:5px}#clock{font-size:13px}#viewport{height:440px}.tag{font-size:10px;padding:8px}.panel{padding:15px}#mode{font-size:10px}}

#viewport{height:570px}
.panel{width:min(570px,100%);padding:20px}
.panel h1{margin:8px 0}
.panel p{margin:10px 0}
.nicklabel{display:block;text-align:left;font-size:12px;color:#add4df;margin:13px 0 6px}
#nickname{width:100%;border:1px solid #4f8391;border-radius:4px;background:#081822;color:#fff;padding:12px;font-size:15px;font-family:inherit;outline:none}
#nickname:focus{border-color:#73f3f6}
.missions{display:flex;justify-content:center;gap:7px;margin:12px 0}
.missions span{font-size:12px;border:1px solid #426879;background:#18333f;padding:7px 10px;color:#d1eaf2;border-radius:4px}
#resultScreen{padding:20px;min-height:570px}
.finish-heading h2{font-size:29px;margin:8px 0;color:#effdff}
.finish-heading p{font-size:13px;color:#a9cedb;margin:0 0 16px}
.score-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:9px}
.score-grid>div,.rankblock>div{border:1px solid #365767;background:#122938;padding:13px;border-radius:6px}
.score-grid small,.rankblock small{display:block;color:#aac8d9;font-size:12px;margin-bottom:6px}
.score-grid strong,.rankblock strong{font-size:25px;color:#72eaf0;display:block;font-variant-numeric:tabular-nums}
progress{width:100%;accent-color:#5ddce5;height:8px;margin:10px 0 0}
.rankblock{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin:10px 0}
.rankblock strong{font-size:22px}
.ending,.feedback{padding:12px 14px;background:#16333e;border-left:3px solid #5be2ea;line-height:1.6;font-size:14px;border-radius:4px}
.ending.pass{background:#123e32;border-color:#51e3a8}
#detailsResult,#growthResult{font-size:13px;color:#accbd5;line-height:1.5}
#resultScreen h3{font-size:16px;margin-bottom:7px}
.table-wrap{max-height:155px;overflow:auto;border:1px solid #365767}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:12px}
th,td{text-align:right;padding:8px;border-bottom:1px solid #294250}
th{background:#193342;color:#b7dbe2;position:sticky;top:0}th:first-child,td:first-child{text-align:left}
.result-note{font-size:11px;color:#a4b9c7}
.result-actions{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.result-actions button{width:100%;margin:0;padding:10px 8px;font-size:13px}
#reset{background:#182d3a;color:#d9e9f1;border:1px solid #4d7384}
@media(max-width:650px){#viewport{height:570px}.panel{padding:15px}.score-grid strong{font-size:21px}#resultScreen{padding:12px}.rankblock strong{font-size:18px}.missions span{font-size:11px;padding:7px}}

/* Opening, combat feedback, and recruitment reveal */
#top .top-right{display:flex;align-items:center;gap:9px}
#soundToggle{font-size:10px;letter-spacing:.3px;margin:0;padding:7px 8px;border:1px solid #4c7786;color:#b8eff1;background:#18333e;white-space:nowrap}
#soundToggle[aria-pressed="false"]{color:#9baeb9;background:#1a2630}
#combo{position:absolute;left:16px;top:69px;pointer-events:none;font-size:12px;color:#c5f8fb;font-weight:800;text-shadow:0 2px 4px #061217}
#combo strong{display:block;font-size:24px;color:#76f5e4;font-variant-numeric:tabular-nums}
#comboFlash{position:absolute;left:50%;top:29%;transform:translateX(-50%);pointer-events:none;text-align:center;color:#ffe07b;font-size:clamp(22px,4vw,36px);font-weight:900;letter-spacing:1px;text-shadow:0 3px 8px #08131d;opacity:0}
#comboFlash.show{animation:combo-pop .8s ease-out both}
@keyframes combo-pop{0%{opacity:0;transform:translate(-50%,10px) scale(.85)}18%{opacity:1;transform:translate(-50%,-4px) scale(1.09)}70%{opacity:1}100%{opacity:0;transform:translate(-50%,-25px) scale(1)}}
#shotFX{position:absolute;inset:0;pointer-events:none;box-shadow:inset 0 0 45px #ffcb6b;opacity:0;z-index:1}
#hitmarker{z-index:2}
#hitmarker.penalty{color:#ffa76f}
.legend .amber{background:#ffbd38;border:1px solid #7b5b25}
#storyLayer{position:absolute;inset:0;z-index:6;background:linear-gradient(125deg,#050c17ed 12%,#0a2635af 72%,#17384172);display:flex;align-items:center;justify-content:center;padding:24px;overflow:hidden}
#storyLayer:before,#storyLayer:after{content:'';position:absolute;left:0;right:0;height:35px;background:#050a13;z-index:1}
#storyLayer:before{top:0}#storyLayer:after{bottom:0}
.story-wrap{width:min(650px,100%);position:relative;z-index:2}
.story-index{color:#86f3f3;letter-spacing:3px;font-size:12px;font-weight:bold}
#storyTitle{margin:16px 0 14px;font-size:clamp(29px,5vw,56px);font-weight:900;line-height:1.14;word-break:keep-all;color:#fff}
#storyBody{font-size:clamp(15px,2.5vw,19px);color:#bce2eb;line-height:1.7;max-width:590px;min-height:75px;word-break:keep-all}
.story-line{height:3px;background:#335e69;border-radius:3px;overflow:hidden;margin:26px 0 10px}
#storyProgress{height:100%;width:0;background:#72f5f0;transition:width .15s linear}
#storySkip{background:#132d39;color:#d8faff;border:1px solid #70bac6;font-size:12px;padding:9px 15px}
.story-animate{animation:story-reveal .6s cubic-bezier(.15,.7,.25,1) both}
@keyframes story-reveal{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:translateY(0)}}
#resultHero{background:linear-gradient(130deg,#302623,#201820);border:1px solid #a86558;padding:23px 18px;text-align:center;position:relative;overflow:hidden;border-radius:8px;margin-bottom:15px}
#resultHero.pass{background:linear-gradient(130deg,#123c35,#174b48);border-color:#64e8be}
#resultHero .kicker{color:#ffc6ad}
#resultHero.pass .kicker{color:#a4f8d7}
#bigVerdict{display:block;font-size:clamp(35px,7vw,76px);font-weight:950;color:#ffaf98;letter-spacing:-1px;line-height:1.1;margin:12px 0 8px;text-shadow:0 0 22px #f57b5433}
#resultHero.pass #bigVerdict{color:#a8ffe0;text-shadow:0 0 26px #59e9a955}
#verdictSub{color:#e0d2c9;font-size:14px;margin:8px 0 0;font-weight:bold}
#resultHero.pass #verdictSub{color:#b9f5df}
#resultHero.reveal{animation:verdict-reveal .75s cubic-bezier(.15,.8,.2,1) both}
@keyframes verdict-reveal{from{opacity:0;transform:scale(.94)}to{opacity:1;transform:scale(1)}}
.result-actions{margin:14px 0}
#recordResult{color:#ffdf86;font-size:13px;font-weight:bold;margin:9px 0}
@media(max-width:650px){#combo{top:103px;font-size:10px}#combo strong{font-size:18px}#soundToggle{font-size:9px;padding:6px}#storyLayer{padding:18px}#top .top-right{gap:4px}}
@media(prefers-reduced-motion:reduce){.story-animate,#resultHero.reveal,#comboFlash.show{animation:none}#comboFlash.show{opacity:1}#storyProgress{transition:none}}
</style></head>
<body>
  <main id="game">
    <header id="top"><div><span class="brand">NOVA</span><span class="sub">TRAINING FACILITY</span></div><div id="stages"></div><div class="top-right"><button id="soundToggle" type="button" aria-pressed="true" title="효과음 켜기/끄기 (M)">SOUND ON</button><span id="clock">READY</span></div></header>
    <section id="viewport">
      <canvas id="scene" tabindex="0" aria-label="3D FPS 훈련장"></canvas>
      <div id="hud"><div class="tag" id="mission">STAGE 01 / 03 <b>에임 훈련</b></div><div class="tag" id="stat">HITS 00</div></div>
      <div id="instruction">훈련장 입장 준비</div>
      <div id="crosshair" aria-hidden="true"><i></i><i></i><i></i><i></i><em></em></div>
      <div id="hitmarker" aria-hidden="true">×</div>
      <div id="combo" class="hidden">COMBO <strong id="comboValue">0</strong></div>
      <div id="comboFlash" aria-live="polite"></div><div id="shotFX" aria-hidden="true"></div>
      <div id="banner" class="hidden"><small id="bannerSub"></small><strong id="bannerTitle"></strong><span id="bannerBody"></span></div>
      <div id="startLayer"><div class="panel"><div class="kicker">NOVA / RECRUIT SELECTION</div><h1>ROAD TO PRO 3D</h1><p>프로팀 NOVA의 신인 선발이 시작됐다. 이번 도전이 너의 프로게이머 커리어를 결정한다.</p>
<div class="missions"><span>01 이동 표적</span><span>02 반응속도</span><span>03 미끼 판별</span></div>
<label for="nickname" class="nicklabel">선수 닉네임</label><input id="nickname" type="text" maxlength="24" placeholder="예: ROOKIE" autocomplete="off">
<div class="control">WASD 이동 · 마우스 시점 · 좌클릭 사격 · ESC 잠금 해제 · M 효과음</div><div class="control">잠금이 지원되지 않으면 마우스로 직접 조준하고 우클릭 드래그 또는 방향키로 시점을 바꾸세요.</div><button id="start" type="button">스토리 시작 ▶</button><p id="error" role="alert"></p></div></div>
      <div id="storyLayer" class="hidden"><div class="story-wrap"><div id="storyCard"><div id="storyIndex" class="story-index"></div><h2 id="storyTitle"></h2><p id="storyBody"></p></div><div class="story-line"><div id="storyProgress"></div></div><button id="storySkip" type="button">건너뛰기 (SPACE)</button></div></div>
      <div id="bottom"><span id="ammo">∞ / TRAINER</span><span id="mode">WASD · 마우스 · ESC</span></div>
    </section>
<section id="resultScreen" class="hidden" aria-live="polite">
<div class="finish-heading"><div class="kicker">NOVA / FINAL EVALUATION</div><h2>입단 심사 결과</h2><p id="resultPlayer"></p></div>
<div id="resultHero"><div class="kicker">PRO TEAM RECRUITMENT</div><strong id="bigVerdict">입단 결과</strong><p id="verdictSub"></p></div>
<div class="score-grid"><div><small>에임</small><strong id="aimResult">0</strong><progress id="aimProgress" max="100" value="0"></progress></div><div><small>반응속도</small><strong id="reactionResult">0</strong><progress id="reactionProgress" max="100" value="0"></progress></div><div><small>상황판단</small><strong id="senseResult">0</strong><progress id="senseProgress" max="100" value="0"></progress></div></div>
<div class="rankblock"><div><small>종합 능력치</small><strong id="averageResult">0.0 / 100</strong></div><div><small>최종 랭크</small><strong id="rankResult">BRONZE</strong></div></div>
<div id="endingMessage" class="ending"></div><p id="detailsResult"></p><div class="feedback" id="feedbackResult"></div>
<div class="result-actions"><button id="retry" type="button">다시 도전하기 ↻</button><button id="reset" type="button">처음부터 시작</button></div>
<p id="recordResult"></p><h3>나의 성장 기록</h3><p id="growthResult"></p><div class="table-wrap"><table><thead><tr><th>도전</th><th>에임</th><th>반응</th><th>판단</th><th>종합</th></tr></thead><tbody id="historyBody"></tbody></table></div>
<p class="result-note">점수와 랭크는 가상 게임용 기준입니다. 새로고침하면 도전 기록이 초기화됩니다.</p>
</section>
    <footer id="gameFooter"><span class="legend"><i class="red"></i>적군 / 표적 <i class="blue"></i>아군 <i class="amber"></i>미끼 <i class="green"></i>사격 신호</span><span id="scoreboard">AIM —　REACTION —　SENSE —</span></footer>
  </main>
  <script>(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const canvas = $('scene'), viewport = $('viewport'), start = $('start');
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const rand = (a, b) => a + Math.random() * (b-a);
  const dot = (a,b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  const sub = (a,b) => a.map((v,i)=>v-b[i]);
  const normalize = v => { const l=Math.hypot(...v)||1; return v.map(x=>x/l); };
  const color = hex => [((hex>>16)&255)/255,((hex>>8)&255)/255,(hex&255)/255];
  const palette = {red:color(0xff564b),blue:color(0x399cff),green:color(0x35ef9d),gray:color(0x60747e),amber:color(0xffb638),white:color(0xebfcff),dark:color(0x162833),cyan:color(0x59edf0)};
  const player = {pos:[0,1.7,6], yaw:0, pitch:0};
  const keys = new Set();
  let gl, program, u, meshes, aspect=1, state='idle', stage=0, targets=[], round=0, hits=0, shots=0, correct=0, samples=[], reactionPhase='', deadline=0, signalStart=0, nextTime=0, message='', lastShot=-1000, lastHit=-1000, lastFrame=0, lastHud=0, scores=[null,null,null], finalSent=false, lockFailed=false, dragging=false, lastMouse=[0,0], recoil=0, pointer=[0,0], detail={};
  let playerName="",attempt=1,history=[];
  let combo=0,bestCombo=0,decoyHits=0,allyHits=0,storyStart=0,storyIndex=-1,comboUntil=0;
  let soundOn=true,audioCtx=null,noiseBuffer=null;
  const storyScenes=[
    {title:'꿈은 세계 무대',body:'수많은 관중 앞에서 승리하는 FPS 프로게이머. 평범한 아마추어 선수인 너는 그 무대를 꿈꿔 왔다.'},
    {title:'NOVA의 신인 선발',body:'오늘, 프로팀 NOVA가 신인 선수를 모집한다. 코치의 메시지: 세 가지 시험으로 네 실력을 증명해 봐.'},
    {title:'실력으로 증명하라',body:'움직이는 표적을 추적하고, 신호에 빠르게 반응하고, 미끼를 구별하라. 세 역량 평균 90점 이상이면 입단 성공이다.'}
  ];
  function enableAudio(){
    if(!soundOn)return;
    try{
      if(!audioCtx){
        const AC=window.AudioContext||window.webkitAudioContext;
        if(!AC)return;
        audioCtx=new AC();
        noiseBuffer=audioCtx.createBuffer(1,Math.floor(audioCtx.sampleRate*.16),audioCtx.sampleRate);
        const d=noiseBuffer.getChannelData(0);
        for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
      }
      if(audioCtx.state==='suspended')audioCtx.resume().catch(()=>{});
    }catch(_e){}
  }
  function tone(freq,endFreq,startTime,duration,volume,shape='sine'){
    const o=audioCtx.createOscillator(),g=audioCtx.createGain();
    o.type=shape;o.frequency.setValueAtTime(freq,startTime);o.frequency.exponentialRampToValueAtTime(Math.max(25,endFreq),startTime+duration);
    g.gain.setValueAtTime(.001,startTime);g.gain.exponentialRampToValueAtTime(volume,startTime+.008);g.gain.exponentialRampToValueAtTime(.001,startTime+duration);
    o.connect(g);g.connect(audioCtx.destination);o.start(startTime);o.stop(startTime+duration+.015);
  }
  function playSound(type){
    if(!soundOn||!audioCtx||audioCtx.state!=='running')return;
    try{
      const t=audioCtx.currentTime;
      if(type==='shot'){
        const src=audioCtx.createBufferSource(),f=audioCtx.createBiquadFilter(),g=audioCtx.createGain();
        src.buffer=noiseBuffer;f.type='lowpass';f.frequency.setValueAtTime(3500,t);f.frequency.exponentialRampToValueAtTime(180,t+.105);
        g.gain.setValueAtTime(.24,t);g.gain.exponentialRampToValueAtTime(.001,t+.125);
        src.connect(f);f.connect(g);g.connect(audioCtx.destination);src.start(t);src.stop(t+.135);
        tone(130,42,t,.095,.17,'triangle');
      } else if(type==='hit'){
        tone(980,1420,t,.09,.15,'sine');tone(1520,1320,t+.045,.09,.08,'triangle');
      } else if(type==='fail'){
        tone(300,125,t,.19,.12,'triangle');
      } else if(type==='combo'){
        [660,880,1100].forEach((f,i)=>tone(f,f*1.06,t+i*.06,.13,.11,'triangle'));
      } else if(type==='clear'){
        [523,659,784,1047].forEach((f,i)=>tone(f,f,t+i*.10,.23,.09,'triangle'));
      } else if(type==='success'){
        [523,659,784,1047,1319].forEach((f,i)=>tone(f,f,t+i*.13,.32,.11,'triangle'));
      } else if(type==='signal'){tone(820,1000,t,.07,.075,'sine');}
    }catch(_e){}
  }
  function toggleSound(){
    soundOn=!soundOn;$('soundToggle').textContent=soundOn?'SOUND ON':'SOUND OFF';$('soundToggle').setAttribute('aria-pressed',String(soundOn));
    if(soundOn)enableAudio();
  }
  function showStoryScene(i){
    storyIndex=i;const scene=storyScenes[i];
    $('storyIndex').textContent='CHAPTER 0'+(i+1)+' / 03';
    $('storyTitle').textContent=scene.title;$('storyBody').textContent=scene.body;
    const card=$('storyCard');card.classList.remove('story-animate');void card.offsetWidth;card.classList.add('story-animate');
  }
  function beginStory(now){
    state='story';storyStart=now;storyIndex=-1;resetPlayer();stage=0;updateSteps();$('clock').textContent='STORY';
    $('storyLayer').classList.remove('hidden');$('storyProgress').style.width='0%';showStoryScene(0);
  }
  function endStory(now){
    if(state!=='story')return;
    $('storyLayer').classList.add('hidden');canvas.focus();beginStage(1,now);updateMode();
  }
  function showCombo(text,now){
    const flash=$('comboFlash');flash.textContent=text;flash.classList.remove('show');void flash.offsetWidth;flash.classList.add('show');comboUntil=now+800;
  }
  function hitEffect(e,penalty=false){
    const marker=$('hitmarker'),r=canvas.getBoundingClientRect(),locked=document.pointerLockElement===canvas;
    marker.style.left=locked?'50%':(e.clientX-r.left)+'px';marker.style.top=locked?'50%':(e.clientY-r.top)+'px';marker.classList.toggle('penalty',penalty);
    lastHit=performance.now();playSound(penalty?'fail':'hit');
  }
  const names=['에임 훈련','반응속도 훈련','상황판단 훈련'];
  const labels=['AIM','REACTION','SENSE'];
  const room=[];

  function shader(type,source){
    const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);
    if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(s));
    return s;
  }
  function matMul(a,b){
    const c=new Float32Array(16);
    for(let col=0;col<4;col++) for(let row=0;row<4;row++) {
      let sum=0;for(let k=0;k<4;k++)sum+=a[k*4+row]*b[col*4+k];c[col*4+row]=sum;
    }return c;
  }
  function perspective(fov,ar,near,far){
    const f=1/Math.tan(fov/2), nf=1/(near-far);
    return new Float32Array([f/ar,0,0,0,0,f,0,0,0,0,(far+near)*nf,-1,0,0,2*far*near*nf,0]);
  }
  function basis(){
    const y=player.yaw,p=player.pitch;
    return {r:[Math.cos(y),0,Math.sin(y)], f:[Math.sin(y)*Math.cos(p),Math.sin(p),-Math.cos(y)*Math.cos(p)], up:[-Math.sin(y)*Math.sin(p),Math.cos(p),Math.cos(y)*Math.sin(p)]};
  }
  function viewMatrix(){
    const {r,f,up}=basis(), p=player.pos;
    return new Float32Array([r[0],up[0],-f[0],0,r[1],up[1],-f[1],0,r[2],up[2],-f[2],0,-dot(r,p),-dot(up,p),dot(f,p),1]);
  }
  function modelMatrix(p,s){return new Float32Array([s[0],0,0,0,0,s[1],0,0,0,0,s[2],0,p[0],p[1],p[2],1]);}
  function geometry(data){
    const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);return {buffer,count:data.length/6};
  }
  function cubeData(){
    const data=[];const faces=[
      [[1,0,0],[[.5,-.5,-.5],[.5,-.5,.5],[.5,.5,.5],[.5,.5,-.5]]],
      [[-1,0,0],[[-.5,-.5,.5],[-.5,-.5,-.5],[-.5,.5,-.5],[-.5,.5,.5]]],
      [[0,1,0],[[-.5,.5,-.5],[.5,.5,-.5],[.5,.5,.5],[-.5,.5,.5]]],
      [[0,-1,0],[[-.5,-.5,.5],[.5,-.5,.5],[.5,-.5,-.5],[-.5,-.5,-.5]]],
      [[0,0,1],[[.5,-.5,.5],[-.5,-.5,.5],[-.5,.5,.5],[.5,.5,.5]]],
      [[0,0,-1],[[-.5,-.5,-.5],[.5,-.5,-.5],[.5,.5,-.5],[-.5,.5,-.5]]]
    ];for(const [n,v] of faces)for(const index of [0,1,2,0,2,3])data.push(...v[index],...n);return data;
  }
  function sphereData(){
    const data=[], rings=12,sides=20;
    function point(i,j){const a=i/rings*Math.PI,b=j/sides*Math.PI*2,n=[Math.sin(a)*Math.cos(b),Math.cos(a),Math.sin(a)*Math.sin(b)];return [...n.map(x=>x*.5),...n];}
    for(let i=0;i<rings;i++)for(let j=0;j<sides;j++) for(const [a,b] of [[i,j],[i+1,j],[i+1,j+1],[i,j],[i+1,j+1],[i,j+1]])data.push(...point(a,b));return data;
  }
  function add(p,s,c,em=0,shape='box'){room.push({p,s,c:color(c),em,shape});}
  function buildRoom(){
    add([0,-.14,-6],[18,.28,32],0x263844);
    add([0,3,-21.9],[18,6,.25],0x213644);
    add([-9,3,-6],[.25,6,32],0x1d3341);
    add([9,3,-6],[.25,6,32],0x1d3341);
    add([0,3,9.9],[18,6,.25],0x1d3341);
    add([0,6,-6],[18,.2,32],0x1a2937);
    for(let x=-8;x<=8;x+=2) add([x,.012,-6],[.023,.025,31.5],0x4b6571,.18);
    for(let z=-21;z<=9;z+=2) add([0,.014,z],[17.6,.027,.023],0x4b6571,.18);
    for(const side of [-1,1]){
      add([side*8.78,.92,-6],[.08,.07,31],0x3db6c7,.85);
      add([side*8.78,4.8,-6],[.08,.07,31],0x3db6c7,.85);
      for(let z=-20;z<=8;z+=5){
        add([side*8.75,3,z],[.36,5.8,.85],0x304957);
        add([side*8.52,2.8,z],[.06,.9,.18],0x82e7f2,.9);
        add([side*8.5,.18,z],[.6,.36,1.2],0x293c47);
      }
    }
    for(let z=-18;z<=7;z+=5){
      add([0,5.81,z],[17,.1,.28],0x3d5464);
      add([0,5.7,z],[9,.05,.13],0x9cdfe9,.92);
    }
    for(let x=-6;x<=6;x+=3){
      add([x,2.4,-21.6],[2.65,4.2,.35],0x344e5d);
      add([x,4.2,-21.35],[2.1,.09,.09],0x4eecf0,.95);
      add([x,2.4,-21.35],[.025,2.8,.08],0x7999a9,.15);
    }
    add([0,.028,6.2],[4,.034,2.2],0x315767,.1);
    add([0,.048,5.1],[4,.035,.055],0x65e3e7,.9);
    add([-2,.048,6.2],[.055,.035,2.2],0x65e3e7,.9);
    add([2,.048,6.2],[.055,.035,2.2],0x65e3e7,.9);
  }
  function initGL(){
    gl=canvas.getContext('webgl',{antialias:true,alpha:false});if(!gl)throw Error('WebGL을 사용할 수 없습니다. 하드웨어 가속이 켜진 Chrome 또는 Edge로 접속해 주세요.');
    program=gl.createProgram();gl.attachShader(program,shader(gl.VERTEX_SHADER,`attribute vec3 aPos;attribute vec3 aNormal;uniform mat4 uModel;uniform mat4 uVP;varying vec3 vNormal;varying vec3 vWorld;void main(){vec4 world=uModel*vec4(aPos,1.0);vWorld=world.xyz;vNormal=normalize(mat3(uModel)*aNormal);gl_Position=uVP*world;}`));
    gl.attachShader(program,shader(gl.FRAGMENT_SHADER,`precision mediump float;varying vec3 vNormal;varying vec3 vWorld;uniform vec3 uColor;uniform vec3 uCamera;uniform float uEmit;void main(){float lit=0.46+0.54*max(dot(normalize(vNormal),normalize(vec3(-0.42,0.82,0.38))),0.0);vec3 col=uColor*mix(lit,1.0,uEmit);float fog=clamp((distance(vWorld,uCamera)-12.0)/40.0,0.0,0.55);gl_FragColor=vec4(mix(col,vec3(0.06,0.11,0.16),fog),1.0);}`));
    gl.linkProgram(program);if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
    gl.useProgram(program);
    u={vp:gl.getUniformLocation(program,'uVP'), model:gl.getUniformLocation(program,'uModel'), color:gl.getUniformLocation(program,'uColor'),camera:gl.getUniformLocation(program,'uCamera'),emit:gl.getUniformLocation(program,'uEmit'),pos:gl.getAttribLocation(program,'aPos'),normal:gl.getAttribLocation(program,'aNormal')};
    meshes={box:geometry(cubeData()),sphere:geometry(sphereData())};gl.enable(gl.DEPTH_TEST);gl.clearColor(.05,.095,.13,1);buildRoom();
  }
  function draw(p,s,c,em=0,shape='box'){
    const mesh=meshes[shape];gl.bindBuffer(gl.ARRAY_BUFFER,mesh.buffer);gl.enableVertexAttribArray(u.pos);gl.enableVertexAttribArray(u.normal);gl.vertexAttribPointer(u.pos,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(u.normal,3,gl.FLOAT,false,24,12);
    gl.uniformMatrix4fv(u.model,false,modelMatrix(p,s));gl.uniform3fv(u.color,c);gl.uniform1f(u.emit,em);gl.drawArrays(gl.TRIANGLES,0,mesh.count);
  }
  function drawDrone(t,now){
    const p=t.p,r=t.r,c=palette[t.kind];
    // A spherical training drone, flanked by stabilizers; core and fins carry the team color.
    draw(p,[2*r,2*r,2*r],c,.65,'sphere');
    draw([p[0],p[1]-.72*r,p[2]],[1.9*r,.24*r,.7*r],palette.dark,.05);
    draw([p[0]-.8*r,p[1],p[2]],[.38*r,.4*r,.5*r],c,.8);
    draw([p[0]+.8*r,p[1],p[2]],[.38*r,.4*r,.5*r],c,.8);
    // Bright aiming lens stays on the side facing the player.
    const toward=normalize(sub(player.pos,p));const center=p.map((v,i)=>v+toward[i]*r*.83);
    draw(center,[.61*r,.61*r,.61*r],t.kind==='gray'?palette.gray:t.kind==='amber'?palette.dark:palette.white,.9,'sphere');
    if(t.kind==='blue'){
      draw([p[0],p[1]+r,p[2]],[.27*r,.55*r,.27*r],palette.blue,.95);
    } else if(t.kind==='amber'){
      draw([p[0],p[1]+r*.84,p[2]],[1.3*r,.28*r,.35*r],palette.amber,.95);
      draw([p[0],p[1]+r*1.03,p[2]],[.48*r,.25*r,.25*r],palette.dark,.35);
    } else if(t.kind==='red'){
      draw([p[0]-.35*r,p[1]+r*.8,p[2]],[.22*r,.39*r,.22*r],palette.red,.9);
      draw([p[0]+.35*r,p[1]+r*.8,p[2]],[.22*r,.39*r,.22*r],palette.red,.9);
    }
    draw([p[0],.036,p[2]],[1.35*r,.025,1.35*r],c,.3,'sphere');
  }
  function render(now){
    const dpr=Math.min(window.devicePixelRatio||1,1.6),w=Math.max(1,Math.round(canvas.clientWidth*dpr)),h=Math.max(1,Math.round(canvas.clientHeight*dpr));
    if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}aspect=w/h;gl.viewport(0,0,w,h);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    const proj=perspective(Math.PI*70/180,aspect,.07,70);
    gl.uniformMatrix4fv(u.vp,false,matMul(proj,viewMatrix()));gl.uniform3fv(u.camera,player.pos);
    for(const o of room)draw(o.p,o.s,o.c,o.em,o.shape);
    for(const t of targets)drawDrone(t,now);
    // Virtual training blaster: separate first-person view, no real weapon model.
    gl.clear(gl.DEPTH_BUFFER_BIT);
    gl.uniformMatrix4fv(u.vp,false,proj);gl.uniform3fv(u.camera,[0,0,0]);
    const bob=(keys.has('w')||keys.has('a')||keys.has('s')||keys.has('d'))?Math.sin(now/130)*.008:0;
    const z=-.72+recoil*.2, y=-.36+bob-recoil*.03, x=.29;
    draw([x,y,z],[.19,.155,.55],palette.dark,.08);
    draw([x,y+.095,z-.06],[.18,.038,.36],color(0x4f6778),.25);
    draw([x,y+.124,z-.13],[.032,.025,.27],palette.cyan,.9);
    draw([x,y+.01,z-.33],[.10,.104,.18],color(0x243b49),.15);
    draw([x,y+.01,z-.435],[.082,.082,.025],recoil>.75?palette.white:palette.cyan,.95);
    draw([x+.02,y-.08,z+.13],[.15,.25,.18],color(0x263946),.04);
  }
  function resetPlayer(){player.pos=[0,1.7,6];player.yaw=0;player.pitch=0;keys.clear();}
  function updateSteps(){
    $('stages').innerHTML=labels.map((s,i)=>`<span class="step ${scores[i]!==null?'done':stage===i+1?'active':''}">${i+1} ${s}</span>`).join('');
    $('scoreboard').textContent=labels.map((s,i)=>s+' '+(scores[i]===null?'—':scores[i])).join('　');
    $('mission').innerHTML=stage?`STAGE ${String(stage).padStart(2,'0')} / 03 <b>${names[stage-1]}</b>`:'TRAINING / READY';
  }
  function showBanner(subtitle,title,body){$('bannerSub').textContent=subtitle;$('bannerTitle').textContent=title;$('bannerBody').textContent=body;$('banner').classList.remove('hidden');}
  function hideBanner(){$('banner').classList.add('hidden');}
  function instruction(text){$('instruction').textContent=text;}
  function aimTarget(now){
    const yaw=player.yaw+rand(-.38,.38),distance=rand(6.2,9.5);
    let x=clamp(player.pos[0]+Math.sin(yaw)*distance,-6,6);
    let z=clamp(player.pos[2]-Math.cos(yaw)*distance,-18,6.5);
    if(Math.hypot(x-player.pos[0],z-player.pos[2])<3){x=clamp(player.pos[0]+Math.cos(yaw)*4,-6,6);z=clamp(player.pos[2]-4,-18,6.5);}
    const base=[x,rand(1.55,2.7),z],level=Math.min(hits/16,1);
    targets=[{p:[...base],base,r:Math.max(.43,.55-level*.12),kind:'red',born:now,phase:rand(0,Math.PI*2),amp:rand(.75,1.2)+level*.55,speed:rand(1.75,2.35)+level*1.35,axis:[Math.cos(yaw),Math.sin(yaw)]}];
    animateTargets(now);
  }
  function animateTargets(now){
    for(const t of targets){
      if(!t.base)continue;
      const v=(now-t.born)/1000*t.speed+t.phase,amplitude=t.amp;
      const o=Math.sin(v)*amplitude;
      t.p[0]=clamp(t.base[0]+o*t.axis[0],-7.3,7.3);
      t.p[1]=clamp(t.base[1]+Math.sin(v*1.35+.4)*amplitude*.34,.75,3.6);
      t.p[2]=clamp(t.base[2]+o*t.axis[1],-19.4,7.4);
    }
  }
  function beginStage(n,now){
    stage=n;state='active';hideBanner();resetPlayer();targets=[];lastHit=-1000;comboUntil=0;$('hitmarker').style.opacity='0';$('comboFlash').classList.remove('show');$('combo').classList.toggle('hidden',n!==1);updateSteps();
    if(n===1){hits=0;shots=0;combo=0;bestCombo=0;deadline=now+15000;aimTarget(now);instruction('15초 동안 움직이는 표적을 추적해 사격하세요. 명중할수록 속도가 빨라집니다.');}
    if(n===2){samples=[];reactionPhase='';beginReaction(now);}
    if(n===3){round=0;correct=0;decoyHits=0;allyHits=0;beginSense(now);}
    updateHud(now);
  }
  function finishStage(score,now){
    scores[stage-1]=clamp(Math.round(score),0,100);state='transition';targets=[];nextTime=now+2400;keys.clear();updateSteps();$('combo').classList.add('hidden');$('hitmarker').style.opacity='0';$('comboFlash').classList.remove('show');playSound('clear');
    showBanner('MISSION COMPLETE',`${names[stage-1]} ${scores[stage-1]}점`,stage<3?`${names[stage]}으로 자동 이동합니다.`:'입단 심사 결과를 불러오는 중입니다.');
    instruction('미션 완료!');$('clock').textContent='CLEAR';
  }
  function beginReaction(now){
    round=samples.length+1;reactionPhase='wait';deadline=now+rand(1400,3200);targets=[{p:[0,1.7,-3.5],r:.76,kind:'gray'}];
    instruction('표적이 초록색으로 바뀔 때까지 기다리세요.');
  }
  function finishReactionTrial(ms,now,text){
    samples.push(clamp(ms,0,1200));reactionPhase='pause';deadline=now+850;targets=[];instruction(text);
  }
  function beginSense(now){
    round++;const advanced=round>=5,count=advanced?4:3;
    deadline=now+(round>=8?3200:round>=5?3700:4300);
    const kinds=['red','blue','amber'];if(advanced)kinds.push('amber');
    for(let i=kinds.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[kinds[i],kinds[j]]=[kinds[j],kinds[i]];}
    targets=kinds.map((kind,i)=>{
      const base=[(i-(count-1)/2)*2.7+rand(-.22,.22),rand(1.45,2.45),rand(-7.3,-5.8)];
      return {p:[...base],base,r:round>=8?.50:.59,kind,born:now,phase:rand(0,Math.PI*2),amp:advanced?.38:.20,speed:advanced?2.0:1.45,axis:[1,0]};
    });
    animateTargets(now);reactionPhase='senseLive';
    instruction('빨간 적군만 사격! 파랑은 아군, 노랑·검정 드론은 미끼입니다.');
  }
  function finishSenseTrial(ok,now,text){
    correct+=ok?1:0;reactionPhase='sensePause';deadline=now+650;targets=[];instruction(text);
  }
  function update(now,dt){
    recoil=Math.max(0,recoil-dt*7);
    $('shotFX').style.opacity=String(Math.max(0,(recoil-.72)*.6));
    if(state==='story'){
      const elapsed=now-storyStart,total=6900;
      if(elapsed>=total){endStory(now);return;}
      const i=Math.min(2,Math.floor(elapsed/2300));if(i!==storyIndex)showStoryScene(i);
      $('storyProgress').style.width=(elapsed/total*100)+'%';
      player.yaw=Math.sin(elapsed/1750)*.19;return;
    }
    if(state==='transition'&&now>=nextTime){if(stage<3)beginStage(stage+1,now);else endGame();}
    if(state!=='active')return;
    animateTargets(now);
    const speed=3.8, x=(keys.has('d')?1:0)-(keys.has('a')?1:0), z=(keys.has('w')?1:0)-(keys.has('s')?1:0), len=Math.hypot(x,z)||1;
    player.pos[0]=clamp(player.pos[0]+(Math.cos(player.yaw)*x+Math.sin(player.yaw)*z)*speed*dt/len,-7.8,7.8);
    player.pos[2]=clamp(player.pos[2]+(Math.sin(player.yaw)*x-Math.cos(player.yaw)*z)*speed*dt/len,-20.1,8.1);
    player.yaw+=((keys.has('arrowright')?1:0)-(keys.has('arrowleft')?1:0))*dt*1.6;
    player.pitch=clamp(player.pitch+((keys.has('arrowup')?1:0)-(keys.has('arrowdown')?1:0))*dt*1.25,-1.2,1.2);
    if(stage===1&&now>=deadline){const accuracy=shots?hits/shots:0;detail.hits=hits;detail.accuracy=Math.round(accuracy*100);detail.bestCombo=bestCombo;finishStage(hits?Math.min(hits/18,1)*65+accuracy*25+Math.min(bestCombo/5,1)*10:0,now);}
    if(stage===2&&now>=deadline){
      if(reactionPhase==='wait'){reactionPhase='fire';signalStart=performance.now();deadline=signalStart+1200;targets[0].kind='green';instruction('FIRE! 지금 초록색 표적을 사격하세요.');}
      else if(reactionPhase==='fire')finishReactionTrial(1200,now,'시간 초과');
      else if(reactionPhase==='pause'){
        if(samples.length===5){const average=samples.reduce((a,b)=>a+b,0)/5;detail.averageMs=Math.round(average);finishStage((650-average)/4.2,now);}
        else beginReaction(now);
      }
    }
    if(stage===3&&now>=deadline){
      if(reactionPhase==='senseLive'){playSound('fail');finishSenseTrial(false,now,'시간 초과 · 다음 상황');}
      else if(reactionPhase==='sensePause'){
        if(round>=10){detail.correct=correct;detail.decoyHits=decoyHits;detail.allyHits=allyHits;finishStage(correct*10-decoyHits*2-allyHits*4,now);}
        else beginSense(now);
      }
    }
  }
  function updateHud(now){
    if(state!=='active')return;
    if(stage===1){$('clock').textContent=`${Math.max(0,(deadline-now)/1000).toFixed(1)} s`;$('stat').textContent=`HITS ${hits} / SHOTS ${shots}`;$('comboValue').textContent=combo+'×';}
    if(stage===2){$('clock').textContent=`${round} / 5`;$('stat').textContent=reactionPhase==='wait'?'WAIT':reactionPhase==='fire'?'FIRE!':'측정 완료';}
    if(stage===3){$('clock').textContent=reactionPhase==='senseLive'?`${Math.max(0,(deadline-now)/1000).toFixed(1)} s`:'NEXT';$('stat').textContent=`ROUND ${round}/10 | 정답 ${correct}`;}
    $('hitmarker').style.opacity=now-lastHit<155?'1':'0';if(comboUntil&&now>=comboUntil){$('comboFlash').classList.remove('show');comboUntil=0;}
  }
  function rayFor(event){
    const {f,r,up}=basis();if(document.pointerLockElement===canvas)return f;
    const rect=canvas.getBoundingClientRect(),x=(2*(event.clientX-rect.left)/rect.width-1)*aspect*Math.tan(Math.PI*70/360),y=(1-2*(event.clientY-rect.top)/rect.height)*Math.tan(Math.PI*70/360);
    return normalize(f.map((v,i)=>v+r[i]*x+up[i]*y));
  }
  function hitTarget(dir){
    let best=null,bestD=Infinity;
    for(const t of targets){
      const d=sub(t.p,player.pos),along=dot(d,dir),perp2=dot(d,d)-along*along;
      if(along>0&&perp2<=t.r*t.r){const distance=along-Math.sqrt(Math.max(0,t.r*t.r-perp2));if(distance<bestD){best=t;bestD=distance;}}
    }return best;
  }
  function shoot(e){
    if(state!=='active'||e.button!==0)return;
    const now=performance.now();
    if(now-lastShot<100||now>=deadline)return;
    if((stage===2&&reactionPhase!=='wait'&&reactionPhase!=='fire')||(stage===3&&reactionPhase!=='senseLive'))return;
    lastShot=now;recoil=1;playSound('shot');
    const t=hitTarget(rayFor(e));
    if(stage===1){
      shots++;
      if(t){
        hits++;combo++;bestCombo=Math.max(bestCombo,combo);hitEffect(e);
        if(combo===3||combo===5||combo===8||combo%10===0){showCombo(combo+' HIT COMBO!',now);playSound('combo');}
        aimTarget(now);
      }else{combo=0;playSound('fail');}
    }
    if(stage===2){
      if(reactionPhase==='wait'){playSound('fail');finishReactionTrial(1000,now,'너무 빨라요! (패널티 1000 ms)');}
      else if(reactionPhase==='fire'){
        if(t&&t.kind==='green'){hitEffect(e);const ms=now-signalStart;finishReactionTrial(ms,now,`${Math.round(ms)} ms`);}
        else {playSound('fail');finishReactionTrial(1000,now,'표적을 놓쳤습니다. (패널티 1000 ms)');}
      }
    }
    if(stage===3&&reactionPhase==='senseLive'){
      if(t?.kind==='red'){hitEffect(e);finishSenseTrial(true,now,'정답! 적군 드론 명중');}
      else if(t?.kind==='blue'){allyHits++;hitEffect(e,true);finishSenseTrial(false,now,'아군 오인 사격! 추가 감점 -4점');}
      else if(t?.kind==='amber'){decoyHits++;hitEffect(e,true);finishSenseTrial(false,now,'미끼에 속았습니다! 추가 감점 -2점');}
      else {playSound('fail');finishSenseTrial(false,now,'오답! 표적을 놓침');}
    }
    updateHud(now);
  }
  function rankFor(n){
    return n>=90?'PRO':n>=80?'DIAMOND':n>=65?'PLATINUM':n>=50?'GOLD':n>=30?'SILVER':'BRONZE';
  }
  function renderResult(){
    const total=Math.round(scores.reduce((a,b)=>a+b,0)/3*10)/10;
    const previous=history.length?history[history.length-1].total:null;
    const oldBest=history.length?Math.max(...history.map(r=>r.total)):null;
    history.push({attempt,scores:[...scores],total});
    $('resultPlayer').textContent=playerName+' 선수 · 도전 '+attempt+'회차';
    ['aim','reaction','sense'].forEach((key,i)=>{
      $(key+'Result').textContent=scores[i]+' / 100';
      $(key+'Progress').value=scores[i];
    });
    $('averageResult').textContent=total.toFixed(1)+' / 100';
    $('rankResult').textContent=rankFor(total);
    const won=total>=90,hero=$('resultHero');
    hero.classList.toggle('pass',won);hero.classList.remove('reveal');void hero.offsetWidth;hero.classList.add('reveal');
    $('bigVerdict').textContent=won?'프로팀 입단 성공!':'프로팀 입단 실패';
    $('verdictSub').textContent=won?'WELCOME TO NOVA — 새로운 프로 커리어의 시작':'합격 기준 90점 · '+(90-total).toFixed(1)+'점 부족';
    $('recordResult').textContent=oldBest!==null&&total>oldBest?'★ 개인 최고 기록 갱신! '+total.toFixed(1)+'점':'개인 최고 기록 '+Math.max(total,oldBest??0).toFixed(1)+'점';
    playSound(won?'success':'fail');
    const ending=$('endingMessage');
    ending.classList.toggle('pass',total>=90);
    ending.textContent=won?'코치: 훌륭한 실력이군. 이제 팀과 함께 프로 무대에 오르자!':'코치: 가능성은 충분해. 약점을 분석하고 다시 도전해 봐. 실패는 성장의 과정이야!';
    $('detailsResult').textContent='에임 명중 '+(detail.hits??0)+'회 · 명중률 '+(detail.accuracy??0)+'% · 최고 콤보 '+(detail.bestCombo??0)+'회 · 평균 사격 반응 '+(detail.averageMs??0)+'ms · 판단 '+(detail.correct??0)+'/10 · 미끼 '+(detail.decoyHits??0)+'회 · 아군 '+(detail.allyHits??0)+'회';
    const least=scores.indexOf(Math.min(...scores));
    const advice=['표적을 따라 조준하고 정확하게 클릭하는 연습을 해 보세요.','신호가 나타나는 순간에 집중하여 사격하세요.','드론의 색과 모양을 확인한 뒤 적군만 선택하세요.'];
    $('feedbackResult').textContent=Math.min(...scores)===100?'코치 피드백: 세 역량 모두 최고 점수입니다!':'코치 피드백 · '+names[least]+': '+advice[least];
    const growth=previous===null?null:Math.round((total-previous)*10)/10;
    $('growthResult').textContent=growth===null?'첫 도전 완료! 다시 도전하면 이전 기록과 성장 정도를 비교할 수 있습니다.':'이전 도전 대비 '+(growth>0?'+':'')+growth.toFixed(1)+'점';
    const tbody=$('historyBody');tbody.replaceChildren();
    for(const row of history.slice().reverse()){
      const tr=document.createElement('tr');
      for(const value of [row.attempt+'회',...row.scores,row.total.toFixed(1)]){
        const td=document.createElement('td');td.textContent=String(value);tr.appendChild(td);
      }
      tbody.appendChild(tr);
    }
    $('viewport').classList.add('hidden');
    $('gameFooter').classList.add('hidden');
    $('resultScreen').classList.remove('hidden');
    $('retry').focus();
  }
  function endGame(){
    if(finalSent)return;finalSent=true;state='finished';targets=[];keys.clear();
    if(document.pointerLockElement===canvas)document.exitPointerLock();
    $('clock').textContent='FINISH';
    renderResult();
  }
  function startGame(withStory=false){
    scores=[null,null,null];detail={};finalSent=false;targets=[];round=0;samples=[];hits=0;shots=0;correct=0;reactionPhase='';keys.clear();lastShot=-1000;lastHit=-1000;recoil=0;dragging=false;combo=0;bestCombo=0;decoyHits=0;allyHits=0;
    $('resultScreen').classList.add('hidden');
    $('viewport').classList.remove('hidden');
    $('gameFooter').classList.remove('hidden');
    $('startLayer').classList.add('hidden');
    canvas.focus();enableAudio();tryLock();if(withStory)beginStory(performance.now());else beginStage(1,performance.now());updateMode();
  }
  function look(dx,dy){player.yaw+=dx*.0025;player.pitch=clamp(player.pitch-dy*.0025,-1.2,1.2);}
  function updateMode(){const locked=document.pointerLockElement===canvas;$('crosshair').style.display=locked?'block':'none';$('mode').textContent=locked?'WASD 이동 · ESC 잠금 해제':'마우스 클릭 조준 · 우클릭 드래그 시점 · WASD';}
  function tryLock(){
    try{if(!canvas.requestPointerLock){lockFailed=true;return;}const p=canvas.requestPointerLock();if(p?.catch)p.catch(()=>{lockFailed=true;updateMode();});}
    catch(_e){lockFailed=true;updateMode();}
  }
  document.addEventListener('pointerlockchange',()=>{keys.clear();dragging=false;updateMode();});
  document.addEventListener('pointerlockerror',()=>{lockFailed=true;updateMode();});
  document.addEventListener('mousemove',e=>{
    if(state!=='active')return;
    if(document.pointerLockElement===canvas){look(e.movementX,e.movementY);}
    else if(dragging){look(e.clientX-lastMouse[0],e.clientY-lastMouse[1]);lastMouse=[e.clientX,e.clientY];}
  });
  canvas.addEventListener('mousedown',e=>{canvas.focus();if(e.button===2&&document.pointerLockElement!==canvas){e.preventDefault();dragging=true;lastMouse=[e.clientX,e.clientY];}else if(e.button===0)shoot(e);});
  window.addEventListener('mouseup',e=>{if(e.button===2)dragging=false;});canvas.addEventListener('contextmenu',e=>e.preventDefault());
  const allowedKeys=['w','a','s','d','arrowup','arrowleft','arrowright','arrowdown'];
  window.addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(k==='m'&&(state==='active'||state==='story'||state==='transition')){toggleSound();e.preventDefault();return;}if(k===' '&&state==='story'){e.preventDefault();endStory(performance.now());return;}if(allowedKeys.includes(k)&&state==='active'){keys.add(k);e.preventDefault();}if(k==='l'&&state==='active'&&document.pointerLockElement!==canvas)tryLock();});
  window.addEventListener('keyup',e=>keys.delete(e.key.toLowerCase()));window.addEventListener('blur',()=>{keys.clear();dragging=false;});
  start.addEventListener('click',()=>{
    if(state!=='idle'||start.disabled)return;
    const value=$('nickname').value.trim();
    if(!value){$('error').textContent='닉네임을 입력하세요.';$('nickname').focus();return;}
    $('error').textContent='';playerName=value;attempt=1;startGame(true);
  });
  $('nickname').addEventListener('keydown',e=>{if(e.key==='Enter'&&!start.disabled)start.click();});
  $('retry').addEventListener('click',()=>{if(state==='finished'){attempt++;startGame(false);}});
  $('storySkip').addEventListener('click',()=>{if(state==='story'){enableAudio();if(document.pointerLockElement!==canvas)tryLock();endStory(performance.now());}});
  $('soundToggle').addEventListener('click',()=>{toggleSound();if(state==='active'||state==='story')canvas.focus();});
  $('reset').addEventListener('click',()=>{
    if(state!=='finished')return;
    state='idle';stage=0;scores=[null,null,null];history=[];targets=[];attempt=1;playerName='';detail={};finalSent=false;resetPlayer();hideBanner();updateSteps();$('stat').textContent='HITS 00';$('clock').textContent='READY';instruction('훈련장 입장 준비');
    $('nickname').value='';$('resultScreen').classList.add('hidden');$('viewport').classList.remove('hidden');$('gameFooter').classList.remove('hidden');$('startLayer').classList.remove('hidden');$('nickname').focus();
  });
  function frame(now){const dt=Math.min(.05,(now-lastFrame)/1000||0);lastFrame=now;update(now,dt);if(state!=='finished'&&!gl.isContextLost())render(now);if(now-lastHud>45){lastHud=now;updateHud(now);}requestAnimationFrame(frame);}
  canvas.addEventListener('webglcontextlost',e=>{
    e.preventDefault();state='idle';keys.clear();targets=[];start.disabled=true;$('storyLayer').classList.add('hidden');
    $('resultScreen').classList.add('hidden');$('viewport').classList.remove('hidden');$('gameFooter').classList.remove('hidden');$('startLayer').classList.remove('hidden');
    $('error').textContent='3D 그래픽 연결이 끊어졌습니다. 페이지를 새로고침한 후 다시 도전해 주세요.';
  });
  try{initGL();updateSteps();updateMode();requestAnimationFrame(frame);}catch(e){start.disabled=true;$('error').textContent=e.message;console.error(e);}
})();
</script>
</body></html>

'''
components.html(GAME_HTML, height=820, scrolling=True)
