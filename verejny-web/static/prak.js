// Prak z karty 21. Souřadnice v mm, osa x je směr letu, z míří nahoru.
// Žlábek vede od x = 0 do 70, střed horní hrany je ve výšce z = 0.
const navodPrak = (() => {
  const steps = {
    start: ['Gumičkový prak krok za krokem', 'Připravte si karton, dvě gumičky a šipku nebo kluzák s tupou špičkou. Nejdřív si přečtěte pravidla bezpečnosti.'],
    dily: ['Vystřihněte dva díly', 'Z vlnitého kartonu vystřihněte pruh 7 × 36 cm a díl 7 × 8 cm. Vlnky mají vést napříč, stejně jako čáry ohybu.', 3600],
    telo: ['Přeložte dlouhý pruh', 'Vyznačte si polovinu v 18 cm. Oba konce zvedněte k sobě a nahoře nechte místo pro žlábek.', 4100],
    zlabek: ['Ohněte žlábek', 'Na kratším dílu odměřte z každé strany 3 cm. Obě stěny ohněte nahoru. Dno bude široké 2 cm.', 4000],
    vlozit: ['Vlepte žlábek', 'Zasuňte žlábek mezi ramena praku. Horní hrany zarovnejte a na obou stranách je spojte papírovou páskou.', 4400],
    svazat: ['Stáhněte ramena', 'Těsně pod žlábkem přitiskněte ramena k sobě. Několikrát je omotejte celou gumičkou.', 4000],
    zarezy: ['Zpevněte okraje a nastřihněte je', 'Oba okraje vzadu přelepte páskou. Pak 1 cm od zadní hrany nastřihněte shora pásku i obě vrstvy kartonu do hloubky 0,5 cm.', 5900],
    uzly: ['Připravte druhou gumičku', 'Druhou gumičku na jednom místě rozstřihněte. Na obou koncích uvažte uzel.', 4000],
    upevnit: ['Zasuňte gumičku', 'Gumičku zasuňte shora do připravených zářezů. Oba uzly musí zůstat venku. Natrženou gumičku vyměňte.', 3900],
    sponka: ['Ohněte sponku do S', 'Vnější nožku trochu odehněte. Vnitřní očko překlopte kolem dlouhého drátu na druhou stranu.', 4400],
    hacek: ['Přilepte sponku uvnitř špičky', 'Rozevřete vlaštovku. Zepředu zasuňte očko, uvnitř ho přilepte páskou a vlaštovku zavřete. Háček míří dozadu. Zkuste, zda drží.', 7900],
    napnout: ['Zahákněte vlaštovku', 'Prak držte pod žlábkem, prsty přes vázací gumičku. Druhou zachyťte háčkem. Hřbet uchopte vzadu a táhněte asi 8 cm zpět.', 5500],
    let: ['Pusťte vlaštovku', 'Miřte jen do volného prostoru, nikdy na lidi ani zvířata. Hřbet srovnejte se žlábkem, křídla držte nad ním a pusťte.', 4300],
  };
  const pi = Math.PI, rad = pi / 180;
  const mix = (a,b,t) => a + (b-a)*t;
  const sides = [-1,1];
  const ink = 0x67452c, dark = 0x203754, red = 0xe94c39, pink = 0xed477c, steel = 0x58728c;
  const shade = (color,k) => (Math.min(255,(color>>16)*k)<<16) |
    (Math.min(255,((color>>8)&255)*k)<<8) | Math.min(255,(color&255)*k);

  // Hloubka každého bodu rozhoduje, co je před kartonem a co za ním.
  // Obraz skládáme ve vyšším rozlišení, do hlavního plátna pak přidáme popisky.
  const buffer = document.createElement('canvas');
  const surface = buffer.getContext('2d');
  let pixels, depth;
  function scene(ctx,w,h,center,width,height,azimuth,elevation) {
    // Cílíme na dva vzorky na CSS pixel v každé ose, na velmi velkých
    // displejích omezíme celkovou plochu hloubkové paměti.
    const ratio = Math.min(Math.max(2,ctx.canvas.width/w),Math.sqrt(4500000/(w*h)));
    const W = Math.round(w*ratio), H = Math.round(h*ratio);
    if (!pixels || buffer.width !== W || buffer.height !== H) {
      buffer.width = W;
      buffer.height = H;
      pixels = surface.createImageData(W,H);
      depth = new Float32Array(W*H);
    }
    const data = pixels.data;
    data.fill(0);
    depth.fill(-Infinity);
    const scale = Math.min((W-28*ratio)/width,(H-78*ratio)/height);
    const c = Math.cos(azimuth*rad), s = Math.sin(azimuth*rad);
    const ce = Math.cos(elevation*rad), se = Math.sin(elevation*rad);
    function project([x,y,z]) {
      x-=center[0]; y-=center[1]; z-=center[2];
      const v = s*x-c*y;
      return [W/2+(c*x+s*y)*scale,H/2+(v*se-z*ce)*scale,(v*ce+z*se)*scale];
    }
    function put(i,z,color,coverage=1) {
      if (z < depth[i]) return;
      depth[i] = z;
      i *= 4;
      if (coverage<1) {
        const under=(1-coverage)*data[i+3]/255;
        const alpha=coverage+under;
        data[i]=((color>>16)*coverage+data[i]*under)/alpha;
        data[i+1]=(((color>>8)&255)*coverage+data[i+1]*under)/alpha;
        data[i+2]=((color&255)*coverage+data[i+2]*under)/alpha;
        data[i+3]=255*alpha;
        return;
      }
      data[i] = color>>16;
      data[i+1] = (color>>8)&255;
      data[i+2] = color&255;
      data[i+3] = 255;
    }
    function triangle(a,b,c,color) {
      if (a[1]>b[1]) [a,b]=[b,a];
      if (b[1]>c[1]) [b,c]=[c,b];
      if (a[1]>b[1]) [a,b]=[b,a];
      const bottom = Math.min(H,Math.ceil(c[1]));
      for (let y=Math.max(0,Math.ceil(a[1]));y<bottom;y++) {
        const [p,q] = y<b[1] ? [a,b] : [b,c];
        const f=(y-a[1])/(c[1]-a[1]), g=(y-p[1])/(q[1]-p[1]);
        let x1=mix(a[0],c[0],f), x2=mix(p[0],q[0],g);
        let z1=mix(a[2],c[2],f), z2=mix(p[2],q[2],g);
        if (x2<x1) { [x1,x2]=[x2,x1]; [z1,z2]=[z2,z1]; }
        const end=Math.min(W,Math.ceil(x2)), dz=(z2-z1)/(x2-x1);
        for (let x=Math.max(0,Math.ceil(x1));x<end;x++) put(y*W+x,z1+dz*(x-x1),color);
      }
    }
    // Vzdálenost od úsečky určuje pokrytí pixelu i na šikmé hraně.
    // Podél delší osy procházíme jen úzký pás kolem tahu.
    function stroke(a,b,color,r,bias,radius=0,gradient=null) {
      const vertical=Math.abs(b[1]-a[1])>Math.abs(b[0]-a[0]);
      const u=vertical?1:0, v=1-u;
      const du=b[u]-a[u], dv=b[v]-a[v], dz=b[2]-a[2];
      const length2=du*du+dv*dv, outer=r+.5;
      const shift=radius && length2 ? dz/Math.sqrt(length2*(length2+dz*dz)) : 0;
      const slope=du?dv/du:0, half=outer*Math.sqrt(1+slope*slope);
      const start=Math.max(0,Math.ceil(Math.min(a[u],b[u])-outer));
      const end=Math.min((vertical?H:W)-1,Math.max(a[u],b[u])+outer);
      for(let x=start;x<=end;x++){
        const dx=x-a[u], center=a[v]+dx*slope;
        const high=Math.min((vertical?W:H)-1,center+half);
        for(let y=Math.max(0,Math.ceil(center-half));y<=high;y++){
          const dy=y-a[v];
          const along=length2 ? (dx*du+dy*dv)/length2 : (dz>0?1:0);
          const t=Math.max(0,Math.min(1,along));
          const d2=(dx-du*t)**2+(dy-dv*t)**2;
          if(d2>=outer*outer) continue;
          let z=a[2]+t*dz+bias, tint=color;
          if(radius) {
            // Nejbližší povrch šikmého drátu je posunutý podél jeho osy.
            // Na koncích přechází do polokoule, kterou sdílejí sousední úseky.
            const across2=(dx-du*along)**2+(dy-dv*along)**2;
            const hit=Math.max(0,Math.min(1,along+shift*Math.sqrt(Math.max(0,r*r-across2))));
            const front=Math.sqrt(Math.max(0,r*r-(dx-du*hit)**2-(dy-dv*hit)**2));
            z=a[2]+hit*dz+front*radius/r;
            tint=shade(color,.45+.86*(front/r)**3);
          } else if(gradient) {
            // Obrys na nakloněné ploše sleduje její hloubku i vedle osy čáry.
            z+=Math.max(0,Math.min(3*ratio,gradient[u]*(dx-du*t)+gradient[v]*(dy-dv*t)));
          }
          put(vertical?x*W+y:y*W+x,z,tint,outer-Math.sqrt(d2));
        }
      }
    }
    function line(a,b,color=ink,size=1) {
      stroke(project(a),project(b),color,size*ratio/2,ratio*.55);
    }
    function face(points,color,edge=ink) {
      const p=points.map(project);
      for(let i=2;i<p.length;i++) triangle(p[0],p[i-1],p[i],color);
      if(!edge)return;
      const [x,y,z]=p[1].map((v,i)=>v-p[0][i]);
      const [u,v,d]=p[2].map((v,i)=>v-p[0][i]);
      const area=x*v-y*u;
      const gradient=Math.abs(area)<1e-6 ? null : [(z*v-y*d)/area,(x*d-z*u)/area];
      for(let i=0;i<p.length;i++) stroke(p[i],p[(i+1)%p.length],edge,ratio*.6,ratio*.2,0,gradient);
    }
    function wire(points,color,radius=1.35) {
      const p=points.map(project), r=Math.max(radius*scale,ratio*1.35);
      for(let i=1;i<p.length;i++) stroke(p[i-1],p[i],color,r,0,radius*scale);
    }
    function finish() {
      surface.putImageData(pixels,0,0);
      ctx.imageSmoothingQuality='high';
      ctx.drawImage(buffer,0,0,w,h);
    }
    function at(p) {
      const [x,y]=project(p);
      return [x/ratio,y/ratio];
    }
    const facing = (x,y,z) => (s*x-c*y)*ce+z*se > 0;
    return {face,line,wire,at,finish,facing};
  }

  function draw(ctx,w,h,step,t,turn,tilt,ease) {
    const move = (from,to) => ease(t,from,to);
    let face, line, wire, at, finish, facing;
    function view(center,width,height,azimuth,elevation) {
      ({face,line,wire,at,finish,facing}=scene(ctx,w,h,center,width,height,azimuth+turn,elevation+tilt));
    }
    const notes=[];
    function label(x,y,text) {
      ctx.font='bold 14px system-ui';
      const size=ctx.measureText(text).width+14;
      x=Math.max(6+size/2,Math.min(w-6-size/2,x));
      ctx.fillStyle='#f8fbfff5';
      ctx.beginPath();
      ctx.roundRect(x-size/2,y-12,size,24,6);
      ctx.fill();
      ctx.fillStyle='#1b2b4b';
      ctx.textAlign='center';
      ctx.textBaseline='middle';
      ctx.fillText(text,x,y);
    }
    function note(point,dx,dy,text) {
      notes.push(()=>{
        const [x,y]=at(point);
        const u=Math.max(42,Math.min(w-42,x+dx)), v=Math.max(61,Math.min(h-50,y+dy));
        ctx.lineWidth=1.5;
        ctx.strokeStyle='#1b2b4b';
        ctx.beginPath(); ctx.moveTo(x,y); ctx.lineTo(u,v); ctx.stroke();
        ctx.fillStyle='#1b2b4b';
        ctx.beginPath(); ctx.arc(x,y,2.7,0,2*pi); ctx.fill();
        label(u,v,text);
      });
    }
    function measure(a,b,offset,text) {
      notes.push(()=>{
        const [x,y]=at(a), [u,v]=at(b);
        const d=Math.hypot(u-x,v-y);
        const nx=(y-v)/d, ny=(u-x)/d;
        ctx.lineWidth=1.3;
        ctx.strokeStyle='#415779';
        ctx.beginPath();
        for(const [i,j] of [[x,y],[u,v]]) {
          ctx.moveTo(i,j);
          ctx.lineTo(i+nx*(offset+Math.sign(offset)*5),j+ny*(offset+Math.sign(offset)*5));
        }
        ctx.moveTo(x+nx*offset,y+ny*offset); ctx.lineTo(u+nx*offset,v+ny*offset); ctx.stroke();
        label((x+u)/2+nx*offset,(y+v)/2+ny*offset,text);
      });
    }
    function dashed(a,b) {
      const along=f=>a.map((v,i)=>mix(v,b[i],f));
      for(let i=0;i<10;i++)line(along(i/10),along((i+.6)/10),red,2.2);
    }

    // Deska tlustá 3 mm. Profil v rovině yz protáhneme ve směru letu.
    function board(a,b,from=0,to=70,color=0xe6b77a,ribs=false) {
      const dy=b[0]-a[0], dz=b[1]-a[1], length=Math.hypot(dy,dz);
      const point=(x,f,k)=>[x,a[0]+dy*f-dz*k/length,a[1]+dz*f+dy*k/length];
      for(const side of sides) {
        const k=side*1.5;
        const light=.93+side*(.09*dy+.04*dz)/length;
        face([point(from,0,k),point(to,0,k),point(to,1,k),point(from,1,k)],shade(color,light));
        if(ribs) for(let d=5;d<length-1;d+=5)
          line(point(from,d/length,k),point(to,d/length,k),shade(color,light*.87),.65);
      }
      for(const f of [0,1])face([point(from,f,-1.5),point(to,f,-1.5),point(to,f,1.5),point(from,f,1.5)],0xf2d098);
      for(const x of [from,to]) {
        face([point(x,0,-1.5),point(x,1,-1.5),point(x,1,1.5),point(x,0,1.5)],0xc88f54);
        const n=Math.round(length/2);
        for(let i=0;i<n;i++)line(point(x,i/n,i%2?1:-1),point(x,(i+1)/n,i%2?-1:1),0x926339,.7);
      }
    }
    function channel(z,angle=pi/2,ribs=false) {
      board([-10,z-31.5],[10,z-31.5],0,70,0xd59d62,ribs);
      for(const side of sides) {
        const base=10+1.5*Math.sin(angle), bottom=z-30-1.5*Math.cos(angle);
        board([side*base,bottom],[side*(base+30*Math.cos(angle)),bottom+30*Math.sin(angle)],0,70,0xf2c488,ribs);
        // Vnější hrana ohybu spojuje spodní vrstvu se stěnou.
        const a=[side*10,z-33], b=[side*(10+3*Math.sin(angle)),z-30-3*Math.cos(angle)];
        face([[0,...a],[70,...a],[70,...b],[0,...b]],0xc58b4b);
        for(const x of [0,70])face([[x,...a],[x,...b],[x,side*10,z-30]],0xc58b4b);
      }
    }
    function strap(side,x,length,amount,drop) {
      const z=drop*(1-amount)+.45, y=side*13;
      const path=[[y+side*3.5,z-12],[y+side*3.5,z],[y-side*3.5,z],[y-side*3.5,z-12]];
      for(let i=1;i<path.length;i++){
        face([[x,...path[i-1]],[x+length,...path[i-1]],[x+length,...path[i]],[x,...path[i]]],
          i===2?0xffefb5:0xf9dc85,0xb38a38);
      }
    }
    function body(tight=0) {
      const neck=mix(166,60,tight);
      const bottom=neck+Math.max(1,146-Math.hypot(neck-34,13));
      for(const side of sides){
        board([side*14.5,0],[side*14.5,-34]);
        board([side*14.5,-34],[side*1.5,-neck]);
        board([side*1.5,-neck],[side*1.5,-bottom]);
      }
    }
    function binding(amount) {
      const points=[];
      for(let i=0;i<3;i++){
        const z=-61-i*2.7;
        points.push([-1.3,-4.1,z],[71.3,-4.1,z],[71.3,4.1,z-1.2],[-1.3,4.1,z-1.2]);
      }
      points.push([-1.3,-4.1,-69.1]);
      const n=amount*(points.length-1), i=Math.floor(n);
      const path=points.slice(0,i+1);
      if(i+1<points.length)path.push(points[i].map((x,j)=>mix(x,points[i+1][j],n-i)));
      wire(path,0x098e87,1.55);
    }
    function frame(tight=1,wrap=1,tape=1,cut=1) {
      body(tight);
      channel(0);
      for(const side of sides){
        strap(side,37,22,1,0);
        if(tape>0)strap(side,1,18,tape,23);
        if(cut>0) {
          line([10,side*9.5,.5],[10,side*16.5,.5],dark,2.6);
          for(const y of [9.5,16.5])line([10,side*y,.5],[10,side*y,-5*cut],dark,2.6);
        }
      }
      if(wrap>0)binding(wrap);
    }
    function knot(x,y,z,side,amount) {
      const path=[[x,y,z]];
      for(let i=0;i<=24;i++) {
        const a=i/24*2*pi;
        path.push([x+amount*2.2*Math.sin(a),y+side*amount*(1.9-1.9*Math.cos(a)),z+amount*1.8*Math.sin(2*a)]);
      }
      path.push([x-2*amount,y+side*8*amount,z+2*amount]);
      wire(path,pink);
    }
    const rest=-26;
    function elastic(mid=rest,z=-6,lift=0) {
      for(const side of sides) {
        const end=-4.5+lift;
        const points=[[10,19*side,end],[10,10*side,end]];
        for(let i=1;i<=16;i++) {
          const u=i/16;
          points.push([mix(10,mid,Math.sin(u*pi/2)),side*10*(1-u),mix(end,z+lift,u)]);
        }
        wire(points,pink);
        knot(10,side*18,end,side,1);
      }
    }
    // Očko se otáčí kolem dlouhé rovné části sponky. Volná nožka míří k ocasu.
    function clip(x,z,bend=1,flip=1) {
      const loop=(u,v)=>[x+u,Math.sin(flip*pi)*v,z-Math.cos(flip*pi)*v];
      const points=[loop(-15.5,1.2)];
      for(let i=0;i<=18;i++) {
        const a=pi*i/18;
        points.push(loop(-4+1.55*Math.sin(a),2.75-1.55*Math.cos(a)));
      }
      for(let i=0;i<=18;i++) {
        const a=pi*i/18;
        points.push(loop(-19-2.15*Math.sin(a),2.15+2.15*Math.cos(a)));
      }
      for(let i=0;i<=24;i++){
        const a=pi*i/24;
        points.push([x+(2.9+1.3*bend)*Math.sin(a),0,z+(2.9+.15*bend)*(Math.cos(a)-1)]);
      }
      points.push([x-15.5,0,z-5.8-3.4*bend]);
      wire(points,steel,.44);
    }
    function plane(x,z,open=0,insertion=1,tape=1) {
      const blue=0x304f76, gap=.65;
      // Spodní přehyb spojuje obě půlky. Bližší půlka se i s křídlem
      // otáčí kolem jeho hrany, vzdálenější nese přilepené očko.
      face([[x,-gap,z],[x-287,-gap,z],[x-287,gap,z],[x,gap,z]],0x93b9ec,blue);
      for(const s of sides) {
        const angle=s<0?open*92*rad:0;
        const c=Math.cos(angle), sn=Math.sin(angle);
        // Tloušťku u špičky určuje sponka. U křídel se obě vrstvy dotýkají.
        const p=(u,v,h)=>[x-u,s*(gap+(v-gap)*c+h*sn),z+h*c-(v-gap)*sn];
        const inside=facing(0,-s*c,sn);
        const root=p(50.36,0,25), tail=p(287,0,25);
        face([p(0,gap,0),p(287,gap,0),tail,root,p(0,gap,4.14)],inside?0xe1efff:0xb6d5fc,blue);
        face([root,p(243.5,80,40),p(287,80,40),tail],0xf3f8ff,blue);
        face([root,p(243.5,80,40),p(142,0,25.08)],0xa9cbf8,blue);
      }
      // Očko vjíždí od čela nad přehyb, nožka klouže pod ním.
      clip(x+26*(1-insertion),z+.85);
      if(tape>0) {
        // Páska překryje drát a přilne k papíru nad i pod očkem.
        const edge=(u,h,press)=>[x-u,-.5-9*(1-tape)+press*(gap+.5),z+h+17*(1-tape)];
        const profile=[[.08,tape],[.75,0],[5.3,0],[6.6,tape]];
        for(let i=1;i<profile.length;i++) {
          const a=profile[i-1], b=profile[i];
          face([edge(8,...a),edge(18,...a),edge(18,...b),edge(8,...b)],i===2?0xffe6a1:0xefcd79,null);
        }
      }
    }

    if(step==='start') {
      view([27,0,-80],168,215,46,32);
      frame();
      elastic();
      note([70,0,-30],50,15,'žlábek');
      note([rest,0,-6],-40,-42,'gumička');
      note([5,-4,-64],-60,27,'držte tady');
    } else if(step==='dily') {
      view([0,18,0],447,296,90,90);
      board([-180,0],[180,0],-95,-25,0xe6b77a,true);
      board([-40,0],[40,0],35,105,0xe6b77a,true);
      measure([-95,-180,2],[-95,180,2],-24,'36 cm');
      measure([-95,180,2],[-25,180,2],-31,'7 cm');
      measure([35,40,2],[105,40,2],-36,'7 cm');
      measure([105,-40,2],[105,40,2],22,'8 cm');
      dashed([-95,0,2],[mix(-95,-25,move(.06,.4)),0,2]);
      for(const y of [-10,10]) if(t>.4)dashed([35,y,2],[mix(35,105,move(.4,.82)),y,2]);
    } else if(step==='telo') {
      const amount=move(.22,.91), angle=amount*Math.acos(13/180);
      const z=180*Math.sin(angle);
      view([35,0,z/2],mix(410,178,amount*amount),249,90-21*amount,53-36*amount);
      for(const side of sides) {
        const y=side*1.5*Math.sin(angle);
        board([y,0],[y+side*180*Math.cos(angle),z],0,70,0xe6b77a,true);
        if(t<.25)measure([0,side*180,2],[0,0,2],side*24,'18 cm');
      }
      if(t<.45)dashed([0,0,1.5],[70,0,1.5]);
    } else if(step==='zlabek') {
      const amount=move(.24,.86), angle=amount*pi/2;
      view([35,0,-30+15*amount],108,112,90-31*amount,79-45*amount);
      channel(0,angle,true);
      if(t<.25) {
        for(const y of [-10,10])dashed([0,y,-29.8],[70,y,-29.8]);
        for(const [a,b] of [[-40,-10],[-10,10],[10,40]])measure([0,a,-30],[0,b,-30],-22,(b-a)/10+' cm');
      }
      if(t>.86)note([67,0,-30],41,31,'dno 2 cm');
    } else if(step==='vlozit') {
      const amount=move(.1,.55), z=54*(1-amount);
      view([35,0,-6-14*amount],156,172,54,24+amount*11);
      body();
      channel(z);
      for(const side of sides){
        const tape=side===1?move(.55,.74):move(.74,.93);
        if(tape>0)strap(side,37,22,tape,25);
      }
      if(t>.92)note([48,-16.5,-6],88,-14,'páska');
    } else if(step==='svazat') {
      const amount=move(.08,.38);
      view([35,0,-73],180,215,58-22*move(.55,1),21);
      frame(amount,move(.38,.93),0,0);
      if(t>.93)note([15,-4,-65],-64,35,'gumička');
    } else if(step==='zarezy') {
      const tape=move(.06,.25), cut=move(.46,.61);
      const side=move(.25,.39), orbit=move(.69,.9);
      view([25,0,-6],108,95,3+35*(1-side)+113*orbit,5+24*(1-side)+43*orbit);
      frame(1,1,tape,cut);
      if(tape>0 && t<.26)note([10,-16.5,23*(1-tape)-5],57,-36,'páska');
      if(t>=.39 && t<.69) {
        measure([0,-16.5,.5],[10,-16.5,.5],-38,'1 cm');
        if(cut>0)note([10,-16.5,-5*cut],58,36,'0,5 cm');
      } else if(t>.9)note([10,16.5,0],44,-49,'zářez');
    } else if(step==='uzly') {
      const open=move(.17,.61), tied=move(.63,.9);
      view([0,0,0],146,91,90,80);
      // Kružnici postupně rozvineme na úsečku stejné délky.
      const angle=Math.max(.001,pi*(1-open));
      for(const side of sides) {
        const path=[];
        for(let i=0;i<=40;i++) {
          const a=i/40*angle, radius=(60-14*tied)/angle;
          path.push([radius*((1+Math.cos(angle))/2-Math.cos(a)),side*radius*Math.sin(a),0]);
        }
        wire(path,pink);
        if(tied>0)knot(...path.at(-1),side,tied);
      }
      if(t<.17)note([60/pi,0,0],-66,38,'rozstřihnout');
      if(t>.9)for(const side of sides)note([0,side*46,0],0,-35,'uzel');
    } else if(step==='upevnit') {
      const end=move(.68,1);
      view([18+9*end,0,-10-70*end],140+28*end,126+89*end,-44+90*end,41-9*end);
      frame();
      elastic(rest,-6,32*(1-move(.11,.45)));
      if(t<.59)note([10,-19,-4+32*(1-move(.11,.45))],62,45,'uzel venku');
    } else if(step==='sponka') {
      const bend=move(.09,.36), flip=move(.48,.91);
      view([-8,0,-2],39,26,10*Math.sin(flip*pi),8+23*Math.sin(flip*pi));
      clip(0,0,bend,flip);
      if(t<.41)note([-15.5,0,-5.8-3.4*bend],-4,38,'nožka');
      if(t>.91)note([-12,0,4.3],0,-38,'očko');
    } else if(step==='hacek') {
      const open=move(.04,.23)-move(.75,.92);
      const insert=move(.28,.48), tape=move(.55,.69);
      view([-2-8*insert,0,0],76-24*insert,46,6+19*open,8+23*open);
      plane(0,0,open,insert,tape);
      if(t>.22 && t<.51)note([26*(1-insert)-19,0,5.7],15,-46,'očko dovnitř');
      if(t>.55 && t<.75)note([-13,-.5-9*(1-tape),5.3+17*(1-tape)],32,-46,'páska uvnitř');
      if(t>.92)note([-15.5,0,-8.35],-15,44,'háček dozadu');
    } else {
      const launch=step==='let';
      const hook=launch?1:move(.1,.31);
      const pull=launch?1:move(.49,.92);
      const wide=launch?1:move(.31,.6);
      const travel=launch?Math.max(0,t-.25):0;
      // Háček se přiblíží k prověšené gumičce. Po uvolnění se šipka
      // rozbíhá s gumičkou a pak letí dál, gumička sklouzne z nožky.
      const duration=.175;
      const distance=travel<duration ? 80*(1-Math.cos(travel/duration*pi/2))
        : 80+(travel-duration)*80*pi/(2*duration);
      const nose=rest-2.6+22*(1-hook)-80*pull+distance;
      const follow=Math.max(0,distance-98)*.87;
      view([mix(-11,-160,wide)+follow,0,-6-54*wide],
        mix(100,529,wide),mix(95,283,wide),-9+25*wide,5+16*wide);
      frame();
      plane(nose,-3.6);
      const catchPoint=rest-80*pull+Math.min(80,distance);
      elastic(catchPoint);
      if(!launch && t<.29)note([rest,0,-6],-25,56,'gumička');
      if(!launch && t>.62) {
        note([12,-4,-64],-64,42,'držte tady');
        measure([rest-80,0,2],[rest,0,2],-46,'8 cm');
      }
      if(launch && !travel)note([55,0,-14],-28,-59,'žlábek');
    }
    finish();
    if(!turn && !tilt) for(const paint of notes)paint();
  }
  return {steps,draw};
})();
