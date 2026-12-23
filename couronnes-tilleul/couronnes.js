/* Couronnes des rois à bandes (23/12/2026). 4 bandes de 170 mm + languette, base à y = 54. Sert à la page des prénoms et au PDF vendu. */
const N="#1d1d1b",W=170;
const etoile=(x,y,r,f)=>`<polygon fill="${f}" points="${[...Array(10)].map((_,k)=>{const q=k%2?r*.45:r,a=k*Math.PI/5;return (x+q*Math.sin(a)).toFixed(2)+","+(y-q*Math.cos(a)).toFixed(2)}).join(" ")}"/>`;
const rond=(x,y,r,f)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}"/>`;
const losange=(x,y,r,f,g)=>`<path fill="${f}" d="M${x} ${y-r}l${r} ${r}-${r} ${r}-${r}-${r}z"/><path fill="${g}" d="M${x} ${y-r*.45}l${r*.45} ${r*.45}-${r*.45} ${r*.45}-${r*.45}-${r*.45}z"/>`;
const fleur=(x,y,r,f,g)=>[0,1,2,3,4].map(k=>{const a=k*2*Math.PI/5;return rond((x+r*.62*Math.sin(a)).toFixed(2),(y-r*.62*Math.cos(a)).toFixed(2),(r*.44).toFixed(2),f)}).join("")+rond(x,y,(r*.36).toFixed(2),g);
const coeur=(x,y,r,f)=>`<path fill="${f}" d="M${x} ${y+r}C${x-r*1.9} ${y-r*.2} ${x-r*.9} ${y-r*1.5} ${x} ${y-r*.45}C${x+r*.9} ${y-r*1.5} ${x+r*1.9} ${y-r*.2} ${x} ${y+r}z"/>`;
const feuille=(x,y,f)=>`<path fill="${f}" d="M${x-5} ${y}q5-6 10 0q-5 6-10 0zM${x-5} ${y}h7"/>`;
const gemme=(x,y,f)=>`<path fill="${f}" d="M${x-6} ${y-2}l3-4h6l3 4-6 8zM${x-6} ${y-2}h12M${x-2.4} ${y-2}l2.4 8 2.4-8"/>`;
const repete=(n,f)=>[...Array(n)].map((_,i)=>f(i,W/n)).join("");
/* chaque modèle : nom, couleurs [fond, bandeau, a, b, c], contour du haut (de x=0 à x=170, mêmes hauteurs aux deux bouts), décor du haut, motif i du bandeau */
const MODELES=[
 {nom:"Étoiles",c:["#f7b500","#fff3c4","#e5007e","#0070c0","#ffffff"],haut:"L28 5L57 27L85 5L113 27L142 5L170 27",y0:27,
  deco:c=>[28,85,142].map((x,i)=>etoile(x,18.5,5.6,c[2+i%2])).join(""),motif:(x,i,c)=>i%2?losange(x,40,6,c[3],c[4]):etoile(x,40.5,6.6,c[2])},
 {nom:"Fleurs",c:["#f49ac1","#ffffff","#e5007e","#f7b500","#1b8a4b"],haut:"a17 19 0 0 1 34 0".repeat(5),y0:26,rel:1,
  deco:c=>repete(5,(i,p)=>fleur(p*(i+.5),17.5,7,i%2?"#ffffff":c[2],c[3])),motif:(x,i,c)=>i%2?feuille(x,40,c[4]):fleur(x,40,7,c[2],c[3])},
 {nom:"Château",c:["#9cc7ea","#dcebf7","#0070c0","#e63b2e","#f7b500"],haut:"h7v-11h20v11h7".repeat(5),y0:19,rel:1,
  deco:c=>repete(5,(i,p)=>`<path fill="${c[i%2?3:2]}" d="M${p*(i+.5)-3.4} 25v-8a3.4 3.4 0 0 1 6.8 0v8z"/>`),motif:(x,i,c)=>i%2?`<path fill="${c[4]}" d="M${x-6} 34h12v6q0 5-6 8q-6-3-6-8zM${x} 34v14M${x-6} 40h12"/>`:`<path fill="${c[3]}" d="M${x-5} 48v-15l11 4-11 4"/>`},
 {nom:"Dragon",c:["#5cb85c","#d9f2c4","#f7b500","#e63b2e","#1b8a4b"],haut:"c8-3 13-10 17-21c1 10 5 18 11.333 21".repeat(6),y0:27,rel:1,
  deco:c=>repete(6,(i,p)=>`<path fill="${c[2+i%2]}" d="M${p*i+9} 26.5c4-3 6-7 7.4-11c1 5 3 8.500 5.200 11z"/>`),motif:(x,i,c)=>i%2?`<ellipse cx="${x}" cy="40.500" rx="5.600" ry="7.200" fill="${c[2]}"/>`+rond(x-2,38,1.4,c[3])+rond(x+2.2,41,1.6,c[3])+rond(x-1.6,44,1.1,c[3]):`<path fill="${c[3]}" d="M${x} 48.500c-6 0-7.500-5-5-9c.6 1.800 1.600 2.400 2.600 2.400c-1.600-4 .6-7.400 3.400-9.400c-.4 3.600 5 5.400 5 10.400c0 3.400-2.400 5.600-6 5.600z"/><path fill="${c[2]}" d="M${x} 48.500c-3 0-3.400-2.600-1.600-4.600c.8-.8 1.400-1.800 1.200-3c2 1.400 3.400 3 3.200 5c-.2 1.600-1.200 2.600-2.800 2.600z"/>`},
 {nom:"Trésor",c:["#8e5bb5","#efe3f8","#f7b500","#e5007e","#59c3d6"],haut:"Q14.75 25 17.25 9L25.25 9Q27.75 25 42.5 27Q57.25 25 59.75 9L67.75 9Q70.25 25 85 27Q99.75 25 102.25 9L110.25 9Q112.75 25 127.5 27Q142.25 25 144.75 9L152.75 9Q155.25 25 170 27",y0:27,
  deco:c=>repete(4,(i,p)=>rond(p*(i+.5),8.6,5,c[2+i%2])+rond(p*(i+.5),21.500,3,c[4])),motif:(x,i,c)=>i%2?`<ellipse cx="${x}" cy="40" rx="5" ry="7" fill="${c[3]}"/><ellipse cx="${x}" cy="40" rx="2.400" ry="4" fill="#fff"/>`:gemme(x,39,c[4])},
 {nom:"Galette",c:["#f2a33a","#fff3d6","#c9691c","#e63b2e","#ffd83d"],haut:"L8 27A20.500 20.500 0 0 1 48.667 27L64.667 27A20.500 20.500 0 0 1 105.333 27L121.333 27A20.500 20.500 0 0 1 162 27L170 27",y0:27,
  deco:c=>[28.333,85,141.667].map(x=>`<path fill="${c[4]}" d="M${x-15} 28.500a15 15 0 0 1 30 0z"/><path fill="none" d="M${x-10} 27.500l9-12.300M${x-3} 28l8-12M${x+4} 28l6-9M${x+10} 27.500l-9-12.300M${x+3} 28l-8-12M${x-4} 28l-6-9"/>`).join(""),
  motif:(x,i,c)=>i%2?coeur(x,41,5,c[3]):`<path fill="${c[4]}" d="M${x-6.500} 46v-10l4 4 2.500-6 2.500 6 4-4v10z"/>`}];
const toile=document.createElement("canvas").getContext("2d");
function taille(t,max){toile.font="100px Bagel, Andika";const l=toile.measureText(t).width/100;return Math.min(15,max/(l+.05*t.length))}
function bande(m,k,nom,couleur){ // k = 1 : le devant, avec le prénom (ou la place pour l'écrire)
  const M=MODELES[m],c=couleur?M.c:Array(5).fill("#fff"),y=M.y0;
  const contour=`M0 54V${y}${M.haut}V54z`,devant=k===1;let bas="";
  if(devant){const f=nom?taille(nom,122):0;
    bas=M.motif(12,0,c)+M.motif(158,0,c)+(nom?`<text x="85" y="${(40+f*.34).toFixed(2)}" text-anchor="middle" font-family="Bagel, Andika" font-size="${f.toFixed(2)}" fill="${couleur?"#fff":"#fff"}" stroke-width="1.500" paint-order="stroke" letter-spacing=".05em" class="nom"></text>`:`<path d="M30 46h110" fill="none" stroke-width=".5" stroke-dasharray="1.500 2"/>`)}
  else bas=repete(8,(i,p)=>M.motif(+(p*(i+.5)).toFixed(2),i,c));
  const s=document.createElement("div");s.className="bande";
  s.innerHTML=`<svg viewBox="-1 -1 182 56" width="182mm" height="56mm" role="img" aria-label="bande ${k} sur 4"><g stroke="${N}" stroke-width=".8" stroke-linejoin="round">
<rect x="169" y="30" width="11" height="24" fill="#ddd"/><path d="${contour}" fill="${c[0]}"/><rect x="0" y="30" width="170" height="20.500" fill="${c[1]}"/>${M.deco(c)}${bas}</g>
<text x="175.300" y="42" font-size="3.500" text-anchor="middle" transform="rotate(90 175.300 42)" font-family="Andika">coller</text><text x="168.500" y="53.300" font-size="2.600" text-anchor="end" font-family="Andika">${k} sur 4</text></svg>`;
  if(nom&&devant)s.querySelector(".nom").textContent=nom;return s}
function feuille4(m,nom,couleur,titre){const d=document.createElement("section");d.className="feuille";const p=document.createElement("p");p.className="mode";const b=document.createElement("b");b.textContent=titre;
  p.append(b,couleur?" Découpe les 4 bandes et colle-les bout à bout. Fais le tour de la tête, coupe ce qui dépasse, ferme.":" Colorie, découpe les 4 bandes et colle-les bout à bout. Fais le tour de la tête, coupe ce qui dépasse, ferme.");
  d.append(p);for(const k of [1,2,3,4])d.append(bande(m,k,nom,couleur));return d}
