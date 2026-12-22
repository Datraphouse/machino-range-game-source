// slide while aiming at an angle to the travel direction. rels = aim minus travel (deg)
window.__slide = async (gun, rels, view, pitch) => { window.__pause=true; const S=__S, T=__fp.THREE, D=Math.PI/180; S.fp=false; S.ads=false;
 const go=async(n,f)=>{for(let i=0;i<n;i++){f&&f(i);__step(1/60);if(i%4==0)await null;}};
 const pr=__lazy.ensureGun(gun); if(pr) await pr; if(S.gun!==gun){__equip(gun);} for(let i=0;i<20&&(S.gun!==gun||S.busy);i++) await go(20);
 const wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)), out=[], W=316,H=290, cols=Math.min(3,rels.length), rows=Math.ceil(rels.length/cols), cv=document.createElement('canvas'); cv.width=W*cols; cv.height=H*rows; const x=cv.getContext('2d');
 const p0=new T.Vector3(0,0,0), src=document.getElementById('c'), B=__bones, y0=S.yaw, travel=0; let k=0;
 for(const rel of rels){ S.move='normal'; S.airborne=false; S.yaw=travel; S.pitch=0; S.vel.set(0,0,0); __man.position.copy(p0); await go(50); S.vel.set(Math.sin(travel)*7,0,Math.cos(travel)*7); S.slideBoostT=-99; __startSlide();
  let jump=0,py=null; const keep=()=>{ S.vel.set(Math.sin(travel)*6,0,Math.cos(travel)*6); __man.position.x=p0.x; __man.position.z=p0.z; S.moveT=Math.min(S.moveT,0.45); };
  await go(60,i=>{ keep(); S.pitch=(pitch||0)*D; S.yaw=travel+rel*D*Math.min(1,i/20); const v=new T.Vector3(); B.mixamorigHips.getWorldDirection(v); const h=Math.atan2(v.x,v.z); if(py!=null) jump=Math.max(jump,Math.abs(wrap(h-py))/D); py=h; });
  const r=B[gun+'_root'], d=new T.Vector3().setFromMatrixColumn(r.matrixWorld,1).negate().normalize(), hv=new T.Vector3(0,0,1).applyQuaternion(B.mixamorigHead.getWorldQuaternion(new T.Quaternion())), wp=n=>B[n].getWorldPosition(new T.Vector3());
  const sh=wp('mixamorigLeftArm').sub(wp('mixamorigRightArm')), hp=wp('mixamorigLeftUpLeg').sub(wp('mixamorigRightUpLeg')), yw=v=>Math.atan2(-v.z,v.x), L=wp('mixamorigLeftFoot'), Rf=wp('mixamorigRightFoot'), g0=__man.position.y;
  out.push({rel, body:+(wrap(__man.rotation.y-travel)/D).toFixed(0), gun:+(wrap(Math.atan2(d.x,d.z)-S.yaw)/D).toFixed(1), aimErr:S.aimErr==null?null:+S.aimErr.toFixed(1), chest:+(wrap(yw(sh)-S.yaw)/D).toFixed(0), hips:+(wrap(yw(hp)-S.yaw)/D).toFixed(0), twist:+(wrap(yw(sh)-yw(hp))/D).toFixed(0), feetY:[+(L.y-g0).toFixed(2),+(Rf.y-g0).toFixed(2)], hipY:+(wp('mixamorigHips').y-g0).toFixed(2), maxStep:+jump.toFixed(0), slide:S.move});
  const c=__camera.clone(), a=(view==null?205:view)*D, P=__man.position; c.fov=42; c.aspect=W/H; c.position.set(P.x+Math.sin(a)*2.9,P.y+1.5,P.z+Math.cos(a)*2.9); c.up.set(0,1,0); c.lookAt(P.x,P.y+0.6,P.z); c.updateProjectionMatrix(); c.updateMatrixWorld(true); __renderer.render(__scene,c);
  const cx=(k%cols)*W, cy=Math.floor(k/cols)*H; x.drawImage(src,cx,cy,W,H); x.fillStyle='#ff0'; x.font='14px sans-serif'; x.fillText('aim '+rel+'\u00b0 from travel',cx+6,cy+16); k++; }
 let im=document.getElementById('shImg'); if(!im){im=document.createElement('img'); im.id='shImg'; im.style.cssText='position:fixed;left:0;top:0;width:100%;z-index:9999'; document.body.appendChild(im);} im.src=cv.toDataURL('image/jpeg',.92); S.vel.set(0,0,0);
 return JSON.stringify(out); };

// real slide through the keyboard: sprint, slide, swing the aim while sliding, then stop or jump
window.__slideReal = async (turn, end, fp) => { window.__pause=true; const S=__S,T=__fp.THREE,D=Math.PI/180,B=__bones,K=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,bubbles:true})),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
 for(const c of ['KeyW','ShiftLeft','KeyC','Space'])K(c,0); S.fp=!!fp; S.move='normal';S.airborne=false;S.crouch=false;S.yaw=0;S.pitch=0;S.vel.set(0,0,0);S.vy=0;S.slideBoostT=-99;__man.position.set(0,0,12); for(let i=0;i<60;i++){__step(1/60);if(i%4==0)await null;}
 K('KeyW',1);K('ShiftLeft',1); let p=null,q=new T.Quaternion(),max={hips:0,chest:0,gun:0},worst=0,seen=0,after=0,ts=-1,yp=0,states=''; const g=S.gun,loc={};
 for(let i=0;i<240;i++){ if(i==70)K('KeyC',1); if(i==72){K('KeyC',0);K('KeyW',0);K('ShiftLeft',0);} if(i>=75&&i<105)S.yaw+=turn*D/30; if(end=='jump'&&i==108){K('Space',1);} if(i==112)K('Space',0); __step(1/60); if(i%4==0)await null;
  const st=S.move=='slide'?'s':S.airborne?'a':'n'; if(states.at(-1)!==st)states+=st; const cur={}; for(const [k,n] of [['hips','mixamorigHips'],['chest','mixamorigSpine2'],['gun',g+'_root']]){ cur[k]=B[n].getWorldQuaternion(new T.Quaternion()); if(p&&i>72){const a=2*Math.acos(Math.min(1,Math.abs(cur[k].dot(p[k]))))/D; if(a>max[k]){max[k]=+a.toFixed(1);loc[k]=i+st;}} } p=cur;
  if(S.move=='slide'){seen++; if(seen>14&&S.aimErr!=null)worst=Math.max(worst,S.aimErr);} }
 return {turn,end,states,slideFrames:seen,worstAim:+worst.toFixed(1),maxDegPerFrame:max,at:loc,bodyVsAim:+(wrap(__man.rotation.y-S.yaw)/D).toFixed(1),legsLeft:S.slOff||0}; };
