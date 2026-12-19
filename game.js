(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const canvas = $('scene'), viewport = $('viewport'), start = $('start');
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const rand = (a, b) => a + Math.random() * (b-a);
  const dot = (a,b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  const sub = (a,b) => a.map((v,i)=>v-b[i]);
  const normalize = v => { const l=Math.hypot(...v)||1; return v.map(x=>x/l); };
  const color = hex => [((hex>>16)&255)/255,((hex>>8)&255)/255,(hex&255)/255];
  const palette = {red:color(0xff564b),blue:color(0x399cff),green:color(0x35ef9d),gray:color(0x60747e),white:color(0xebfcff),dark:color(0x162833),cyan:color(0x59edf0)};
  const player = {pos:[0,1.7,6], yaw:0, pitch:0};
  const keys = new Set();
  let gl, program, u, meshes, aspect=1, state='idle', stage=0, targets=[], round=0, hits=0, shots=0, correct=0, samples=[], reactionPhase='', deadline=0, signalStart=0, nextTime=0, message='', lastShot=-1000, lastHit=-1000, lastFrame=0, lastHud=0, scores=[null,null,null], finalSent=false, lockFailed=false, dragging=false, lastMouse=[0,0], recoil=0, pointer=[0,0], detail={};
  let receivedAttempt=null;
  const names=['에임 훈련','반응속도 훈련','상황판단 훈련'];
  const labels=['AIM','REACTION','SENSE'];
  const room=[];

  function streamlit(type,data={}) {
    if(window.parent!==window) window.parent.postMessage({isStreamlitMessage:true,type,...data}, '*');
  }
  function setHeight() {streamlit('streamlit:setFrameHeight',{height:Math.ceil($('game').getBoundingClientRect().height)+6});}
  window.addEventListener('message', e => {
    if(e.source!==window.parent || !e.data || e.data.type!=='streamlit:render') return;
    receivedAttempt=e.data.args?.attempt ?? receivedAttempt;
    setHeight();
  });
  streamlit('streamlit:componentReady',{apiVersion:1});
  if(typeof ResizeObserver!=='undefined') new ResizeObserver(setHeight).observe($('game'));
  setHeight();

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
    draw(center,[.61*r,.61*r,.61*r],t.kind==='gray'?palette.gray:palette.white,.9,'sphere');
    if(t.kind==='blue'){
      draw([p[0],p[1]+r,p[2]],[.27*r,.55*r,.27*r],palette.blue,.95);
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
  function aimTarget(){
    // Choose a nearby angular region from the player's current position, bounded by the room.
    const y=player.yaw+rand(-.43,.43), distance=rand(6,10);
    let x=clamp(player.pos[0]+Math.sin(y)*distance,-7.0,7.0);
    let z=clamp(player.pos[2]-Math.cos(y)*distance,-19,7.3);
    if(Math.hypot(x-player.pos[0],z-player.pos[2])<2){x=clamp(player.pos[0]+Math.cos(y)*4,-7,7);z=clamp(player.pos[2]-4,-19,7.3);}
    targets=[{p:[x,rand(1.25,2.6),z],r:.58,kind:'red'}];
  }
  function beginStage(n,now){
    stage=n;state='active';hideBanner();resetPlayer();targets=[];updateSteps();
    if(n===1){hits=0;shots=0;deadline=now+15000;aimTarget();instruction('15초 동안 훈련 드론을 최대한 많이 명중시키세요.');}
    if(n===2){samples=[];reactionPhase='';beginReaction(now);}
    if(n===3){round=0;correct=0;beginSense(now);}
    updateHud(now);
  }
  function finishStage(score,now){
    scores[stage-1]=clamp(Math.round(score),0,100);state='transition';targets=[];nextTime=now+2400;keys.clear();updateSteps();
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
    round++;deadline=now+4500;
    const left={p:[rand(-4,-1.7),rand(1.25,2.5),rand(-8,-3)],r:.65},right={p:[rand(1.7,4),rand(1.25,2.5),rand(-8,-3)],r:.65};
    if(Math.random()<.5){left.kind='red';right.kind='blue';}else{left.kind='blue';right.kind='red';}
    targets=[left,right];reactionPhase='senseLive';instruction('빨간 적군 드론만 사격! 파란 아군은 보호하세요.');
  }
  function finishSenseTrial(ok,now,text){
    correct+=ok?1:0;reactionPhase='sensePause';deadline=now+650;targets=[];instruction(text);
  }
  function update(now,dt){
    recoil=Math.max(0,recoil-dt*7);
    if(state==='transition'&&now>=nextTime){if(stage<3)beginStage(stage+1,now);else endGame();}
    if(state!=='active')return;
    const speed=3.8, x=(keys.has('d')?1:0)-(keys.has('a')?1:0), z=(keys.has('w')?1:0)-(keys.has('s')?1:0), len=Math.hypot(x,z)||1;
    player.pos[0]=clamp(player.pos[0]+(Math.cos(player.yaw)*x+Math.sin(player.yaw)*z)*speed*dt/len,-7.8,7.8);
    player.pos[2]=clamp(player.pos[2]+(Math.sin(player.yaw)*x-Math.cos(player.yaw)*z)*speed*dt/len,-20.1,8.1);
    player.yaw+=((keys.has('arrowright')?1:0)-(keys.has('arrowleft')?1:0))*dt*1.6;
    player.pitch=clamp(player.pitch+((keys.has('arrowup')?1:0)-(keys.has('arrowdown')?1:0))*dt*1.25,-1.2,1.2);
    if(stage===1&&now>=deadline){const accuracy=shots?hits/shots:0;detail.hits=hits;detail.accuracy=Math.round(accuracy*100);finishStage(hits?Math.min(hits/18,1)*70+accuracy*30:0,now);}
    if(stage===2&&now>=deadline){
      if(reactionPhase==='wait'){reactionPhase='fire';signalStart=performance.now();deadline=signalStart+1200;targets[0].kind='green';instruction('FIRE! 지금 초록색 표적을 사격하세요.');}
      else if(reactionPhase==='fire')finishReactionTrial(1200,now,'시간 초과');
      else if(reactionPhase==='pause'){
        if(samples.length===5){const average=samples.reduce((a,b)=>a+b,0)/5;detail.averageMs=Math.round(average);finishStage((650-average)/4.2,now);}
        else beginReaction(now);
      }
    }
    if(stage===3&&now>=deadline){
      if(reactionPhase==='senseLive')finishSenseTrial(false,now,'시간 초과 · 다음 상황');
      else if(reactionPhase==='sensePause'){
        if(round>=10){detail.correct=correct;finishStage(correct*10,now);}
        else beginSense(now);
      }
    }
  }
  function updateHud(now){
    if(state!=='active')return;
    if(stage===1){$('clock').textContent=`${Math.max(0,(deadline-now)/1000).toFixed(1)} s`;$('stat').textContent=`HITS ${hits} / SHOTS ${shots}`;}
    if(stage===2){$('clock').textContent=`${round} / 5`;$('stat').textContent=reactionPhase==='wait'?'WAIT':reactionPhase==='fire'?'FIRE!':'측정 완료';}
    if(stage===3){$('clock').textContent=reactionPhase==='senseLive'?`${Math.max(0,(deadline-now)/1000).toFixed(1)} s`:'NEXT';$('stat').textContent=`ROUND ${round}/10 | 정답 ${correct}`;}
    $('hitmarker').style.opacity=now-lastHit<150?'1':'0';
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
    const now=performance.now();if(now-lastShot<100)return;lastShot=now;recoil=1;
    if((stage===2&&reactionPhase!=='wait'&&reactionPhase!=='fire')||(stage===3&&reactionPhase!=='senseLive'))return;
    const t=hitTarget(rayFor(e));
    if(stage===1){if(now>=deadline)return;shots++;if(t){hits++;lastHit=now;aimTarget();}}
    if(stage===2){
      if(reactionPhase==='wait'){finishReactionTrial(1000,now,'너무 빨라요! (패널티 1000 ms)');}
      else if(reactionPhase==='fire'){
        if(t&&t.kind==='green'){lastHit=now;const ms=now-signalStart;finishReactionTrial(ms,now,`${Math.round(ms)} ms`);}
        else finishReactionTrial(1000,now,'표적을 놓쳤습니다. (패널티 1000 ms)');
      }
    }
    if(stage===3&&reactionPhase==='senseLive'){
      if(t?.kind==='red'){lastHit=now;finishSenseTrial(true,now,'정답! 적군 드론 명중');}
      else if(t?.kind==='blue'){finishSenseTrial(false,now,'오답! 아군 드론에 명중');}
      else {finishSenseTrial(false,now,'오답! 표적을 놓침');}
    }
    updateHud(now);
  }
  function endGame(){
    if(finalSent)return;finalSent=true;state='finished';targets=[];keys.clear();
    if(document.pointerLockElement===canvas)document.exitPointerLock();
    showBanner('ALL MISSIONS COMPLETE','최종 결과',`에임 ${scores[0]} · 반응속도 ${scores[1]} · 상황판단 ${scores[2]}`);
    $('clock').textContent='FINISH';
    streamlit('streamlit:setComponentValue',{value:{aim:scores[0],reaction:scores[1],sense:scores[2],detail,attempt:receivedAttempt},dataType:'json'});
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
  window.addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(allowedKeys.includes(k)&&state==='active'){keys.add(k);e.preventDefault();}if(k==='l'&&state==='active'&&document.pointerLockElement!==canvas)tryLock();});
  window.addEventListener('keyup',e=>keys.delete(e.key.toLowerCase()));window.addEventListener('blur',()=>{keys.clear();dragging=false;});
  start.addEventListener('click',()=>{if(state!=='idle')return;$('startLayer').classList.add('hidden');canvas.focus();tryLock();beginStage(1,performance.now());updateMode();});
  function frame(now){const dt=Math.min(.05,(now-lastFrame)/1000||0);lastFrame=now;update(now,dt);render(now);if(now-lastHud>45){lastHud=now;updateHud(now);}requestAnimationFrame(frame);}
  try{initGL();updateSteps();updateMode();requestAnimationFrame(frame);}catch(e){start.disabled=true;$('error').textContent=e.message;console.error(e);}
})();
