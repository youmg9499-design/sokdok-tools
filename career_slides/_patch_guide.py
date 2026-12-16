import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("let g=G.find(x=>x.id===q.get('g'))||G.find(x=>x.id===rec[0])||G[0], i=0;","let g=G.find(x=>x.id===q.get('g'))||G.find(x=>x.id===rec[0])||G[0], i=0, END=false;")
rep("document.querySelectorAll('.cg-tab').forEach(b=>b.onclick=()=>{g=G.find(x=>x.id===b.dataset.g);i=0;","document.querySelectorAll('.cg-tab').forEach(b=>b.onclick=()=>{g=G.find(x=>x.id===b.dataset.g);i=0;END=false;")
rep("$$('cg_prev').disabled=i===0; $$('cg_next').disabled=i===g.n-1;",
"""$$('cg_prev').disabled=i===0&&!END; $$('cg_next').disabled=END;
  let ov=$$('cg_end');if(!ov){ov=document.createElement('div');ov.id='cg_end';ov.style.cssText='position:absolute;inset:0;background:#F8F5EF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;padding:20px';$$('cg_frame').appendChild(ov)}
  ov.style.display=END?'flex':'none';
  if(END){const nx=G[G.indexOf(g)+1];const fromRes=/career\\.html/.test(document.referrer||'')&&!/career_guide/.test(document.referrer||'');
   const B='border:none;border-radius:999px;padding:14px 26px;font:inherit;font-size:17px;font-weight:800;cursor:pointer;text-decoration:none;display:inline-block';
   ov.innerHTML=`<div style="font-size:15px;font-weight:800;color:#A8864A;letter-spacing:.06em">${g.name} 가이드 끝</div><div style="font-size:clamp(20px,3vw,30px);font-weight:900;color:#2E2E2E">다음에 무엇을 할까요?</div>
   <div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center">${nx?`<button id="cg_nx" style="${B};background:#fff;border:1.5px solid #E6DFD2;color:#2E2E2E">다음 계열: ${nx.name} →</button>`:''}
   <a href="career.html" style="${B};background:linear-gradient(135deg,#D9B978,#C29A55);color:#fff">🧭 ${fromRes?'내 진로 지도로 돌아가기':'진로 적성검사 하러 가기'}</a></div>
   <button id="cg_again" style="background:none;border:none;font:inherit;font-size:14px;color:#7a7468;cursor:pointer;text-decoration:underline">${g.name} 처음부터 다시 보기</button>`;
   if(nx)$$('cg_nx').onclick=()=>{g=nx;i=0;END=false;try{history.replaceState(null,'','?'+new URLSearchParams({...Object.fromEntries(q),g:g.id}))}catch(e){}render(true);window.scrollTo({top:0,behavior:'smooth'})};
   $$('cg_again').onclick=()=>{i=0;END=false;render()};}""")
rep("const go=d=>{const k=i+d;if(k>=0&&k<g.n){i=k;render()}};","const go=d=>{if(END){if(d<0){END=false;render()}return}const k=i+d;if(k>=0&&k<g.n){i=k;render()}else if(k===g.n){END=true;render()}};")
open(p,'w',encoding='utf-8').write(s);print('ok')
