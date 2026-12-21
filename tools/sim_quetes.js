#!/usr/bin/env node
// Simulation de la chaîne de quêtes de Prionriu.
// Charge le VRAI code de index.html (règles, carte, quêtes, brume) dans un bac à sable sans DOM, puis joue une
// partie automatique : pour chaque quête (dans l'ordre), construit ce qu'elle demande, attend la production,
// lève la brume au besoin, récupère la récompense. Signale tout blocage et toute ressource négative.
// Usage : node tools/sim_quetes.js [nbGraines=12] [saison=0..3|toutes] [--detail]
const fs=require("fs"), vm=require("vm"), path=require("path");
const html=fs.readFileSync(path.join(__dirname,"..","index.html"),"utf8");
const src=html.slice(html.indexOf("<script>")+8, html.lastIndexOf("</script>"));
const args=process.argv.slice(2).filter(a=>!a.startsWith("--")), DETAIL=process.argv.includes("--detail");
const NSEED=+args[0]||12, SAIS=args[1]===undefined||args[1]==="toutes"?[0,1,2,3]:[+args[1]];

const stub=()=>{ const f=function(){}; const p=new Proxy(f,{get:(t,k)=>k===Symbol.toPrimitive?()=>0:(k in t&&k!=="name"&&k!=="length"?t[k]:p),set:(t,k,v)=>{t[k]=v;return true;},apply:()=>p,construct:()=>p}); return p; };
const sb={console,Math,JSON,Object,Array,Map,Set,Promise,Date,performance,setTimeout:()=>0,clearTimeout:()=>0,setInterval:()=>0,
  document:stub(),window:stub(),localStorage:{getItem:()=>null,setItem:()=>{}},Image:function(){return stub();},addEventListener:()=>{},
  requestAnimationFrame:()=>0,innerWidth:1280,innerHeight:800,devicePixelRatio:1,location:{protocol:"file:"},fetch:()=>Promise.reject(),Audio:function(){return stub();},
  AudioContext:function(){return stub();},navigator:{}};
sb.globalThis=sb; vm.createContext(sb);

// Harnais ajouté à la fin du script du jeu (même portée lexicale)
const harnais=`
;globalThis.__H={
  get G(){return G}, map, N, BLD, QUETES, DEBUT, RES, VILLAGES, REL, CASTLE:()=>CASTLE, SEED:()=>SEED,
  nouvelle(seed,sais){ buildMap(seed); appliquer(neuf()); dbgSaison=sais; },
  construire, coutDe, update, tickQuetes, recupere, qCourante, qFait, qProg, explorer, coutBrume, frontiere, ameliorer, coutAmelio,
  raisonRefus, debloque, envoyer, nivRel, nbComptoirs, capStock, capPop, peutPayer, lvCell, LV_POP, LV_TEMPS, PRIX, ROAD_COST, multi, actif, compte,
  sMult, lvMult, dureeVoyage, autourEau, autourRoute, proche
};`;
sb.toast=()=>{};
try{ vm.runInContext(src+harnais,sb,{filename:"index.html"}); }catch(e){ console.error("chargement:",e); process.exit(2); }
const H=sb.__H;
// neutralise les effets de bord UI après chargement
for(const f of ["toast","sfx","refreshUI","majSide","majMarche","majCommerce","majQuetes","notifQuete"]) { try{ vm.runInContext(`${f}=function(){}`,sb); }catch(e){} }

const N=H.N;
function sites(type){ // tuiles valides (révélées) pour un bâtiment, tri : meilleures d'abord (eau/route voisines)
  const out=[]; for(let j=0;j<N;j++) for(let i=0;i<N;i++){ if(H.raisonRefus(type,i,j)===null) out.push([i,j,H.multi(i,j)]); }
  return out.sort((a,b)=>b[2]-a[2]); }
function caseValide(type,i,j){ // tuile non révélée qui serait valide si révélée (pour savoir quelle brume lever)
  const c=H.map[j][i]; if(c.vu) return false; c.vu=true; const r=H.raisonRefus(type,i,j); c.vu=false; return r===null; }
function manque(cout){ const m={}; for(const k in cout) if(H.G.res[k]<cout[k]) m[k]=cout[k]-H.G.res[k]; return m; }
const rate0=()=>{ // production nette/s approximative par ressource (hors brume), pour savoir si une ressource peut venir
  const r={}; const G=H.G; for(let j=0;j<N;j++) for(let i=0;i<N;i++){ const t=H.map[j][i].b; if(!t) continue; const d=H.BLD[t];
    if(d.besoin&&!H.actif(t,i,j)) continue; const m=H.multi(i,j)*H.sMult(t)*H.lvMult(H.lvCell(i,j)); if(d.prod) for(const k in d.prod) r[k]=(r[k]||0)+d.prod[k]*m; }
  r.or=(r.or||0)+Math.floor(G.pop)*.01; return r; };

function partie(seed,sais){
  H.nouvelle(seed,sais); const G=H.G, log=[], problemes=[];
  let t0=0, qi=0, negatif=false, last=0, T=0;
  const quetes=H.QUETES, details=[];
  const MAXQ=3*3600;   // plus d'1 h de jeu sur une seule quête = blocage
  const note=(m)=>problemes.push(`[graine ${seed} saison ${sais}] ${m}`);
  let brumeDepensee={bois:0,or:0}, nbBrume=0;
  const stepSecs=(n)=>{ for(let s=0;s<n;s++){ H.update(1); T++; H.tickQuetes(); arrivees();
      for(const k of H.RES) if(G.res[k]<-1e-9){ if(!negatif){ negatif=true; note(`ressource négative ${k}=${G.res[k]}`); } } } };
  const arrivees=()=>{};
  // construit un bâtiment s'il est débloqué et abordable ; lève la brume si aucune tuile valide n'est visible
  function bati(type){
    if(!H.debloque(type)) return "verrouillé";
    const s=sites(type);
    if(!s.length){ // lever la brume jusqu'à voir une tuile valide
      return explore(type); }
    const m=manque(H.coutDe(type)); if(Object.keys(m).length) return m;
    return H.construire(type,s[0][0],s[0][1])?"ok":"refus"; }
  function explore(type){ // lève la case de brume frontière la moins chère qui rapproche d'une tuile valide (celle qui est valide, sinon la plus proche du château)
    const cs=H.CASTLE(); let best=null,bs=1e9;
    for(let j=0;j<N;j++) for(let i=0;i<N;i++){ if(!H.frontiere(i,j)) continue; const cb=H.coutBrume(i,j);
      let sc=Math.hypot(i-cs.i,j-cs.j); if(type&&caseValide(type,i,j)) sc-=100;
      // vise la tuile d'eau / de nature la plus proche : approximation par la distance au premier site valide hors brume
      if(type){ const tg=cibles(type); if(tg.length){ sc=Math.min(...tg.map(([x,y])=>Math.hypot(i-x,j-y)))+ (caseValide(type,i,j)?-50:0); } }
      if(sc<bs){ bs=sc; best=[i,j,cb]; } }
    if(!best) return "pas de brume";
    const m=manque(best[2]); if(Object.keys(m).length) return m;
    H.explorer(best[0],best[1]); nbBrume++; brumeDepensee.bois+=best[2].bois; brumeDepensee.or+=best[2].or; return "brume"; }
  function cibles(type){ // tuiles (même cachées) où le bâtiment serait valide ignorant la brume
    const out=[]; for(let j=0;j<N;j++) for(let i=0;i<N;i++){ const c=H.map[j][i]; const vu=c.vu; c.vu=true; const r=H.raisonRefus(type,i,j); c.vu=vu; if(r===null) out.push([i,j]); } return out; }

  // soutien : fabrique ce qui manque (producteur débloqué) avec des plafonds raisonnables
  function soutien(m){
    const prod={bois:"scierie",pierre:"carriere",ble:"champ_ble",poisson:"pecheur"}; const R=rate0();
    for(const k in m){ const b=prod[k]; if(!b) continue; if((R[k]||0)>0 && H.compte(b)>=1 && !(R[k]<0.05)) continue;
      if(H.compte(b)>=({scierie:3,carriere:3,champ_ble:8,pecheur:3})[b]) continue; if(!H.debloque(b)) continue; const r=bati(b); if(r==="ok") return true; }
    return false; }

  function nourriture(){ // si la population risque de mourir de faim, ajoute un champ/pêcheur si abordable
    const R=rate0(), conso=Math.floor(G.pop)*.02; const nourr=(R.ble||0)+(R.poisson||0);
    if(nourr<conso*1.15){ for(const b of ["champ_ble","pecheur"]){ if(H.compte(b)<8 && H.debloque(b)){ const m=manque(H.coutDe(b)); if(!Object.keys(m).length){ const r=bati(b); if(r==="ok") return true; } } } }
    return false; }

  function agir(q){ const c=q.cond; let r;
    if(c.b){ if(H.compte(c.b)>=c.n) return true; r=bati(c.b); if(r==="ok") return true;
      if(typeof r==="object") soutien(r); else if(r==="verrouillé") return "verrou"; return false; }
    if(c.routes){ // pose un chemin sur une tuile valide près des bâtiments
      const have=G.q.routes||0; if(have>=c.routes) return true; const cands=sites("route"); if(!cands.length){ const r3=explore("route"); if(typeof r3==="object") soutien(r3); return false; }
      const m=manque(H.coutDe("route")); if(Object.keys(m).length){ soutien(m); return false; }
      H.construire("route",cands[0][0],cands[0][1]); return true; }
    if(c.pop){ const maxp=H.capPop(); if(maxp<c.pop){ const r2=bati("maison"); if(typeof r2==="object") soutien(r2); } nourriture(); return false; }
    if(c.res){ nourriture(); if(c.res==="farine"&&H.compte("moulin_eau")<1) bati("moulin_eau"); const tgt=c.res; if(tgt==="ble"&&(rate0().ble||0)<.1) bati("champ_ble"); return false; }
    if(c.lvb){ // monter un bâtiment : habitants suffisants, puis le moins cher
      const need=H.LV_POP[c.lvb]; if(Math.floor(G.pop)<need){ if(H.capPop()<need){ const r2=bati("maison"); if(typeof r2==="object") soutien(r2); } nourriture(); return false; }
      let cur=0, cand=null; for(let j=0;j<N;j++) for(let i=0;i<N;i++){ const cl=H.map[j][i]; if(!cl.b) continue; const lv=H.lvCell(i,j); if(lv>=c.lvb-1&&lv<c.lvb&&!cl.up&&(sums(H.coutAmelio(cl.b,lv+1))<1e9)&&["champ_ble","maison","scierie","carriere","pecheur","ferme","entrepot"].includes(cl.b)){ const co=sums(H.coutAmelio(cl.b,lv+1)); if(!cand||co<cand.co) cand={i,j,co,cb:cl.b,lv}; } }
      if(!cand) return false; const co=H.coutAmelio(cand.cb,cand.lv+1); const m=manque(co); if(Object.keys(m).length){ soutien(m); return false; }
      H.ameliorer(cand.i,cand.j); return false; }
    if(c.car){ // envoie des caravanes avec le contrat abordable le plus rentable
      if(!H.nbComptoirs()) { bati("comptoir"); return false; }
      if(H.G.com.car.length<H.nbComptoirs()){ const v=H.VILLAGES[0], niv=H.nivRel(v.id);
        const ok=v.contrats.filter(k=>k.niv<=niv&&H.peutPayer(k.donne)).sort((a,b)=>(b.recoit.or||0)-(a.recoit.or||0))[0]; if(ok) H.envoyer(v.id,ok.id);
        else { // il manque de quoi : produire blé / poisson
          nourriture(); if(H.compte("pecheur")<1) bati("pecheur"); } }
      return false; }
    if(c.niv){ return agir({cond:{car:99}}); }
    return false; }
  const sums=o=>Object.values(o).reduce((a,b)=>a+b,0);

  // ---- boucle principale
  const rap=[]; let nbq=0;
  while(true){
    const q=H.qCourante(); if(!q) break;
    const debut=T, res0={...G.res}, pop0=Math.floor(G.pop); brumeDepensee={bois:0,or:0}; nbBrume=0;
    let bloque=false, vusRes=null;
    const resMin={}; for(const k of H.RES) resMin[k]=G.res[k];
    while(!H.G.q.done[q.id]){
      const ag=agir(q); if(ag==="verrou"){ note(`quête « ${q.id} » : bâtiment requis verrouillé`); bloque=true; break; }
      stepSecs(1);
      for(const k of H.RES) resMin[k]=Math.min(resMin[k],G.res[k]);
      if(T-debut>MAXQ){ bloque=true; const R=rate0();
        note(`BLOCAGE quête « ${q.id} » après ${Math.round((T-debut)/60)} min — stock ${fmt(G.res)}, pop ${Math.floor(G.pop)}/${H.capPop()}, prod/s ${fmt(R,2)}`); break; }
    }
    if(bloque) { rap.push({id:q.id,sec:T-debut,blocage:true,res0,pop0}); return {rap,problemes,fin:T,ok:false}; }
    H.recupere(q.id);
    rap.push({id:q.id,t:q.t,sec:T-debut,res0,pop0,res1:{...G.res},pop1:Math.floor(G.pop),brume:nbBrume,brumeCout:{...brumeDepensee},cap:H.capStock()});
  }
  return {rap,problemes,fin:T,ok:true};
}
const fmt=(o,d=0)=>Object.entries(o).filter(([k])=>k!=="rate").map(([k,v])=>k[0]+k[1]+":"+(+v).toFixed(d)).join(" ");

// ---- exécution
const NOMS=["printemps","été","automne","hiver"]; let tot={ok:0,ko:0}; const probs=[], agr={};
for(const sais of SAIS) for(let s=1;s<=NSEED;s++){
  const r=partie(s*37+5,sais); r.ok?tot.ok++:tot.ko++; probs.push(...r.problemes);
  r.rap.forEach(q=>{ const a=agr[q.id]||(agr[q.id]={id:q.id,t:q.t,sec:[],pop0:[],res0:[],brume:[],bl:0}); a.sec.push(q.sec); a.pop0.push(q.pop0); a.res0.push(q.res0); if(q.brume) a.brume.push(q.brume); if(q.blocage) a.bl++; });
  if(DETAIL) console.log(`graine ${s*37+5} ${NOMS[sais]} : ${r.ok?"OK":"BLOQUÉ"} ${Math.round(r.fin/60)} min`);
}
const med=a=>{ const b=[...a].sort((x,y)=>x-y); return b[Math.floor(b.length/2)]; };
const mm=s=>s>=60?(s/60).toFixed(1)+" min":Math.round(s)+" s";
console.log(`Parties : ${tot.ok} réussies, ${tot.ko} bloquées (${NSEED} cartes × ${SAIS.length} saison(s))\n`);
console.log("quête".padEnd(11)+"durée médiane / pire   départ (stocks médians) : bois ble pierre or farine poisson | pop | cases de brume levées");
let cumul=0;
for(const q of H.QUETES){ const a=agr[q.id]; if(!a) continue; const m=k=>Math.round(med(a.res0.map(r=>r[k])));
  cumul+=med(a.sec);
  console.log(q.id.padEnd(11)+(mm(med(a.sec)).padStart(9)+" / "+mm(Math.max(...a.sec)).padEnd(9))+`  bois ${m("bois")} blé ${m("ble")} pierre ${m("pierre")} or ${m("or")} farine ${m("farine")} poisson ${m("poisson")} | pop ${med(a.pop0)} | brume ${a.brume.length?med(a.brume):0}${a.bl?"  ⚠ bloqué "+a.bl+"×":""}`); }
console.log(`\nDurée totale médiane (somme des médianes) : ${mm(cumul)}`);
const uniq=[...new Set(probs)]; console.log(uniq.length?"\nPROBLÈMES ("+uniq.length+") :\n"+uniq.slice(0,25).join("\n"):"\nAucun blocage, aucune ressource négative.");
process.exit(tot.ko?1:0);
