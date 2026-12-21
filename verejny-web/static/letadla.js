// Jednotky jsou mm. Každý přehrávač má vlastní čas, natočení i ovládání.
document.querySelectorAll('[data-letadlo], [data-prak]').forEach(box => {
  const prak = box.hasAttribute('data-prak');
  if (prak && typeof navodPrak === 'undefined') return;
  const name = box.dataset.letadlo;
  const paper = prak ? {} : JSON.parse(box.dataset.sklady);
  const title = box.closest('section').querySelector('h2').textContent;
  const sequences = {
    sipka: ['stred', 'rohy', 'okraje', 'spicka', 'trup', 'kridla', 'otevrit'],
    kluzak: ['stred', 'rohy', 'trojuhelnik', 'noveRohy', 'zamek', 'trup', 'kridla', 'otevrit'],
    tryskac: ['stred', 'rohy', 'okraje', 'spicka', 'dozadu', 'rohyTryskace', 'zpet', 'trup', 'kridla', 'otevrit', 'konce'],
    krouzky: ['prouzky', 'stocit', 'prilepit', 'srovnat'],
  };
  const rings = name === 'krouzky';
  const actions = prak ? Object.keys(navodPrak.steps) : ['start', ...sequences[name]];
  const last = actions.length - 1;
  const steps = prak ? navodPrak.steps : {
    start: [title + ' krok za krokem', rings
      ? 'Připravte si brčko, papír, pravítko, nůžky a izolepu.'
      : 'Připravte si papír A4 a pravítko. Každý pohyb si můžete zastavit a zopakovat.'],
    stred: ['Vyznačte střed', 'Položte papír na výšku. Přiložte pravý dlouhý okraj k levému, uhlaďte ohyb a papír zase otevřete.', 4200],
    rohy: ['Přehněte horní rohy', 'Nejdřív levý roh, pak pravý. Oba horní okraje přiložte přesně ke středové čáře.', 4000],
    okraje: ['Přehněte šikmé okraje', 'Oba šikmé okraje přiložte ještě jednou ke středu. Ohyby pořádně uhlaďte.', 4000],
    spicka: ['Otupte špičku', 'Od špičky odměřte 1 cm. V tom místě ji přehněte dolů přes všechny vrstvy, ať nepíchá.', 3400],
    trojuhelnik: ['Sklopte trojúhelník', 'Celou špičku přehněte dolů podél spodní hrany obou složených rohů. Hrot leží na středové čáře.', 3400],
    noveRohy: ['Přehněte nové rohy', 'Oba horní rohy přehněte tak, aby se na středové čáře dotkly 2,5 cm nad hrotem.', 4500],
    zamek: ['Zamkněte rohy', 'Oba rohy přidržte. Zvedněte jen volnou špičku pod nimi, přehněte ji nahoru přes oba rohy a uhlaďte.', 4400],
    dozadu: ['Přiložte nos k zadnímu okraji', 'Otočte papír na hladkou stranu. Tupou špičku sklopte dolů přesně k zadnímu okraji.', 4900],
    rohyTryskace: ['Složte nové rohy', 'Otočte papír zpátky. Přehněte oba horní rohy ke středu a sklady důkladně uhlaďte.', 5400],
    zpet: ['Vraťte špičku dopředu', 'Papír znovu otočte. Zvedněte jen špičku a přehněte ji nahoru tam, kde vykukuje zpod rohů.', 4700],
    trup: name === 'kluzak'
      ? ['Zámeček nechte venku', 'Otočte papír zámečkem dolů. Přiložte obě poloviny k sobě a položte kluzák na bok. Zámeček je zvenku.', 4800]
      : ['Schovejte sklady dovnitř', (name === 'tryskac' ? 'Otočte papír sklady nahoru. ' : '') +
        'Zvedněte obě poloviny k sobě podél středu. Položte letadlo na bok, špičkou doprava.', name === 'tryskac' ? 5100 : 4200],
    kridla: ['Ohněte křídla', 'Od spodní hrany odměřte 2,5 cm. V té výšce ohněte jedno křídlo dolů. Na druhé straně udělejte totéž.', 5200],
    otevrit: ['Rozevřete křídla', 'Chyťte letadlo zespodu za hřbet. Rozevřete křídla do mírného V a zezadu zkontrolujte, že jsou stejně vysoko.', 4900],
    konce: ['Zvedněte konce křídel', 'Na obou křídlech ohněte nahoru proužek široký 1,5 cm. Zkontrolujte je zezadu. Tryskáč házejte jen rukou.', 5700],
    prouzky: ['Vystřihněte dva proužky', 'Oba proužky budou široké 2,5 cm. Na přední kroužek ustřihněte 13 cm a na zadní 25 cm.', 3400],
    stocit: ['Slepte kroužky', 'Každý proužek stočte do kruhu. Konce nechte asi 1 cm přes sebe a spojte je izolepou.', 5000],
    prilepit: ['Přilepte je na brčko', 'Použijte rovné brčko dlouhé aspoň 18 cm. Malý kroužek přilepte vpředu, velký vzadu. Oba stojí nad brčkem.', 5200],
    srovnat: ['Srovnejte kroužky', 'Podívejte se zezadu skrz oba kroužky. Středy mají být nad brčkem v jedné řadě. Házejte malým kroužkem dopředu.', 4400],
  };
  const icon = path => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg>`;
  const arrow = icon('M4 12h16m-7-7 7 7-7 7');
  const expand = icon('M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5');
  const replay = icon('M4 10a8 8 0 1 1 1 7M4 4v6h6');
  const play = icon('M7 4l12 8-12 8Z');
  const pause = icon('M8 5v14m8-14v14');
  box.innerHTML = `
    <div class="fold-player" role="group" aria-label="${title} ve 3D">
      <div class="fold-stage">
        <canvas tabindex="0" aria-label="3D model ${prak ? 'praku' : 'letadla'}. Otáčejte tažením nebo šipkami na klávesnici."></canvas>
        <div class="fold-bar">
          <strong></strong>
          <button type="button" class="fold-reset" aria-label="Vrátit původní pohled" title="Vrátit původní pohled">${replay}</button>
          <button type="button" class="fold-expand"></button>
        </div>
        <span class="fold-hint">${icon('M5 10c-6 4 0 8 7 8s13-4 7-8M8 14l4 4-4 4M12 3v9')}Tažením otáčíte</span>
      </div>
      <div class="fold-body">
        <div class="fold-copy" aria-live="polite" aria-atomic="true"></div>
        <div class="fold-controls">
          <button type="button" class="fold-prev" title="Zpět" aria-label="Zpět">${arrow}</button>
          <button type="button" class="fold-play"></button>
          <input type="range" min="0" max="1000" value="0" aria-label="Průběh kroku">
          <button type="button" class="fold-next"></button>
        </div>
      </div>
    </div>
    <dialog aria-label="Zvětšený návod – ${title}"></dialog>`;
  const find = selector => box.querySelector(selector);
  const player = find('.fold-player');
  const copy = find('.fold-copy');
  const captions = actions.map(action => {
    const [heading, description] = steps[action];
    const caption = document.createElement('div');
    caption.innerHTML = '<h3></h3><p></p>';
    caption.querySelector('h3').textContent = heading;
    caption.querySelector('p').textContent = description;
    caption.setAttribute('aria-hidden', 'true');
    copy.append(caption);
    return caption;
  });
  const canvas = find('canvas');
  const ctx = canvas.getContext('2d');
  if (!ctx || !window.ResizeObserver) return;

  const pi = Math.PI;
  const rad = pi / 180;
  const mix = (a, b, t) => a + (b - a) * t;
  function ease(t, from, to) {
    const u = Math.max(0, Math.min(1, (t - from) / (to - from)));
    return u * u * (3 - 2 * u);
  }

  // Kolmice k ose přehybu se otáčí v prostoru. Body na ose zůstávají na místě.
  function fold([[ax, ay], [bx, by]], angle) {
    const length = Math.hypot(bx - ax, by - ay);
    const nx = (by - ay) / length, ny = (ax - bx) / length;
    return (x, y) => {
      const d = (x - ax) * nx + (y - ay) * ny;
      const shift = d * (Math.cos(angle) - 1);
      return [x + nx * shift, y + ny * shift, d * Math.sin(angle)];
    };
  }
  const flat = (x, y) => [x, y, 0];
  const centerLine = [[0, 0], [0, 297]];
  const diagonal = Math.hypot(210, 297);
  const spine = paper.kridla?.osa[0][0];
  const paired = ['rohy', 'okraje', 'noveRohy', 'rohyTryskace'];
  const bodySteps = ['trup', 'kridla', 'otevrit', 'konce'];

  // Vrstvy každé plochy jsou seřazené odspodu. Levá polovina zrcadlí pravou.
  function model(action, t, near, above) {
    const faces = [], guides = [];
    const sides = [-near, near];
    const add = (layers, side, transform) => {
      faces.push({ layers, side, point(x, y) {
        const [u, v, w] = transform(x, y);
        return [side * u, v, w];
      }});
    };
    const line = (a, b, active = true) => guides.push({a, b, active});
    if (action === 'stred') {
      const amount = ease(t, .12, .46) - ease(t, .57, .92);
      for (const side of above ? [-1, 1] : [1, -1]) {
        add(paper.list, side, side === 1 ? fold(centerLine, amount * pi) : flat);
      }
      line(flat(0, 0), flat(0, 297), t < .92);
    } else if (!bodySteps.includes(action)) {
      const part = paper[action];
      // I při šikmém pohledu musí být celá zvednutá špička nad oběma rohy.
      if (above) for (const side of sides) add(part.pevna, side, flat);
      for (const side of sides) {
        const amount = paired.includes(action)
          ? (side === -1 ? ease(t, .1, .49) : ease(t, .51, .9))
          : action === 'zamek' ? ease(t, .31, .76)
          : ease(t, action === 'spicka' ? .45 : .16, .9);
        add(part.volna, side, fold(part.osa, pi * amount));
        if (amount < 1 && (action !== 'zamek' || above)) line(...part.osa.map(([x, y]) => flat(side*x, y)));
      }
      if (!above) for (const side of sides) add(part.pevna, side, flat);
      if (paired.includes(action)) {
        line(flat(0, part.osa[0][1]), flat(0, 297), false);
      }
    } else {
      const angle = 88 * rad * (action === 'trup' ? ease(t, .29, .75) : 1);
      const body = fold(centerLine, angle);
      for (const side of sides) {
        if (action === 'trup') {
          add(paper.trup, side, body);
          continue;
        }
        // Každé další otočení začíná na pohyblivé hraně předchozího ohybu.
        const amount = action === 'kridla' ? (side === 1 ? ease(t, .15, .5) : ease(t, .55, .91)) : 1;
        const spread = action === 'konce' ? 1 : action === 'otevrit' ? ease(t, .06, .57) : 0;
        const slope = angle - 173 * rad * amount + 96 * rad * spread;
        const hinge = (base, x0, a) => (x, y) => {
          const [u, v, w] = base(x0, y);
          return [u + (x - x0) * Math.cos(a), v, w + (x - x0) * Math.sin(a)];
        };
        const wing = hinge(body, spine, slope);
        const exterior = side === near;
        if (exterior) add(paper.kridla.pevna, side, body);
        if (action === 'konce') {
          const end = paper.konce;
          const up = side === -1 ? ease(t, .19, .43) : ease(t, .44, .68);
          const tip = hinge(wing, end.osa[0][0], slope + up * 79 * rad);
          if (!above) add(end.volna, side, tip);
          add(end.pevna, side, wing);
          if (above) add(end.volna, side, tip);
          if (up < 1) line(...end.osa.map(([x,y]) => {
            const [u,v,w] = wing(x,y);
            return [side*u,v,w];
          }));
        } else add(paper.kridla.volna, side, wing);
        if (!exterior) add(paper.kridla.pevna, side, body);
        if (action === 'kridla' && exterior && amount < 1) {
          line(...paper.kridla.osa.map(([x, y]) => [side * x * Math.cos(angle), y, x * Math.sin(angle)]));
        }
      }
      if (action === 'trup' && t < .65) line(flat(0, paper.nos), flat(0, 297));
    }
    return {faces, guides};
  }

  let step = 0, progress = 0, turn = 0, tilt = 0;
  function draw() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    const dpr = Math.min(3, window.devicePixelRatio || 1);
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
    }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    ctx.lineJoin = ctx.lineCap = 'round';
    if (prak) return navodPrak.draw(ctx, w, h, actions[step], progress, turn, tilt, ease);
    const action = actions[step || last], time = step ? progress : 1;
    if (rings) return drawRings(action, time, w, h);

    // Převrácení listu proběhne před ohybem. Vrstvy už jsou uložené z nové strany.
    const flip = ['dozadu', 'rohyTryskace', 'zpet'].includes(action) || (action === 'trup' && name !== 'sipka');
    const start = action === 'dozadu' ? .18 : 0;
    const roll = flip ? pi * (1 - ease(time, start, start + .26)) : 0;
    const t = flip ? Math.max(0, (time - start - .26) / (.74 - start)) : time;
    const phase = bodySteps.indexOf(action);
    const upright = phase < 0 ? 0 : phase === 0 ? ease(t, .28, .96) : 1;
    const wings = phase >= 2 ? 1 : phase === 1 ? ease(t, .28, .67) : 0;
    const rear = phase > 2 ? 1 : phase === 2 ? ease(t, 0, .48) : 0;
    const open = phase > 2 ? 1 : phase === 2 ? ease(t, .74, 1) : 0;
    const tips = phase === 3 ? ease(t, 0, .17) - ease(t, .87, 1) : 0;
    const check = phase === 3 ? ease(t, .62, .77) - ease(t, .87, 1) : 0;
    // Při přiblížení zámečku je z mírného nadhledu vidět, jak se hrot zvedá nad rohy.
    const lockZoom = action === 'zamek' ? ease(t, 0, .22) - ease(t, .82, 1) : 0;
    const yaw = (turn - 26 * lockZoom + 77 * upright - 51 * wings - 26 * rear + 54 * (open - tips)) * rad;
    const pitch = (tilt + 18 + 18 * lockZoom + 44 * upright + 4 * wings + 24 * rear - 43 * open - 25 * tips + 68 * check) * rad;
    const c = Math.cos(yaw), s = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    function rotate([x, y, z]) {
      const u = x*Math.cos(roll) + z*Math.sin(roll);
      const depth = z*Math.cos(roll) - x*Math.sin(roll);
      const v = s * u + c * y;
      return [c * u - s * y, v * cp - depth * sp, v * sp + depth * cp];
    }
    const {faces, guides} = model(action, t, rotate([1,0,0])[2] < 0 ? -1 : 1, rotate([0,0,1])[2] >= 0);
    // Měřítko závisí na kroku, nikdy na ručním natočení.
    const lock = action === 'zamek';
    const zoom = lock ? lockZoom
      : action === 'spicka' ? ease(t, 0, .34) : actions[step-1] === 'spicka' ? 1 - ease(time, 0, .18) : 0;
    const compact = name === 'kluzak' ? (action === 'trojuhelnik' ? ease(t, .56, 1) : step === 0 || step > 3 ? 1 : 0)
      : name === 'tryskac' ? (action === 'dozadu' ? ease(t, .56, 1) : step === 0 || step > 5 ? 1 : 0) : 0;
    const fit = Math.min(w - 32, h - 54) / mix(diagonal, 294, compact);
    const detail = lock ? Math.min(w / 124, h / 116) : Math.min(w / 48, h / 70);
    const scale = mix(fit, detail, zoom);
    const focusY = lock ? paper.zamek.osa[0][1] : 20;
    const centerY = mix(fit * mix(148.5, 199, compact), detail * focusY, zoom) / scale;
    const project = ([x, y, z]) => {
      const [u, v] = rotate([x, y - centerY, z]);
      return [w / 2 + scale * u, h / 2 + scale * v];
    };
    for (const face of faces) drawFace(face, rotate, project);
    if (roll > 0) return;
    for (const {a, b, active} of guides) {
      ctx.setLineDash(active ? [6, 5] : [3, 4]);
      ctx.strokeStyle = active ? '#e03b32' : '#687fa1';
      ctx.lineWidth = active ? 2.4 : 1;
      ctx.beginPath();
      ctx.moveTo(...project(a));
      ctx.lineTo(...project(b));
      ctx.stroke();
    }
    ctx.setLineDash([]);
    if (turn || tilt) return;
    const at = (x, y) => project(flat(x, y));
    if (!lock && zoom > .9) dimension(at(0, 0), at(0, 10), '1 cm');
    if (action === 'kridla' && t < .32) dimension(at(0, 297), project([0, 297, spine]), '2,5 cm');
    if (action === 'stred' && t < .18) direction(at(94, 148), at(-94, 148), 32);
    if (paired.includes(action)) {
      const corner = {rohy: [95,10], okraje: [98,115], noveRohy: [97,112], rohyTryskace: [58,159]}[action];
      for (const sign of [-1, 1]) {
        if (t > (sign < 0 ? .16 : .57)) continue;
        const [x,y] = fold(paper[action].osa, pi)(...corner);
        direction(at(sign * corner[0], corner[1]), at(sign * x, y), -20 * sign);
      }
    }
    if (action === 'spicka' && zoom === 1 && t < .56) direction(at(-2, 0), at(-2, 20), 65);
    if (lock && t >= .18 && t < .34) direction(at(0, 210), at(0, 2 * focusY - 210), 52);
    const moves = {trojuhelnik:[0,8,202], dozadu:[0,12,294], zpet:[0,294,103]};
    if (moves[action] && t < .28) {
      const [x,a,b] = moves[action];
      direction(at(x,a), at(x,b), 52);
    }
    if (action === 'konce' && t > .16 && t < .46) {
      const [x,y] = project([73,297,39]);
      label(x,y+21,'1,5 cm');
    }
  }

  function label(x,y,value) {
    ctx.font = 'bold 15px system-ui';
    ctx.fillStyle = '#1b2b4b';
    ctx.textAlign = 'center';
    ctx.fillText(value, Math.max(32, Math.min(canvas.clientWidth-32, x)), y);
  }

  // Proužek se stáčí od středu po kružnici. Délka se nemění, poslední
  // centimetr obvodu se překryje. Páska a brčko jsou samostatné plochy.
  function drawRings(action, t, w, h) {
    const n = actions.indexOf(action);
    const separate = n === 1 ? ease(t,.12,.68) : 1;
    const roll = n === 2 ? ease(t,0,.92) : n > 2 ? 1 : 0;
    const mount = n === 3 ? ease(t,0,.26) : n === 4 ? 1 : 0;
    const check = n === 4 ? ease(t,0,.35) - ease(t,.62,.9) : 0;
    const yaw = (turn + 35 * roll + 25 * mount - 60 * check) * rad;
    const pitch = (tilt + 8 + 42 * roll + 19 * mount + 21 * check) * rad;
    const scale = Math.min(w-32,h-66) / mix(284, 237, mount);
    const parts = [];
    function project([x,y,z]) {
      z -= 34 * roll;
      const v = x*Math.sin(yaw) + y*Math.cos(yaw);
      return [w/2 + scale*(x*Math.cos(yaw) - y*Math.sin(yaw)),
              h/2 + scale*(v*Math.cos(pitch) - z*Math.sin(pitch)), v*Math.sin(pitch)+z*Math.cos(pitch)];
    }
    function surface(corners, color, edges) {
      const points = corners.map(project);
      parts.push({points, color, edges, depth: points.reduce((a,p)=>a+p[2],0)/points.length});
    }
    function band(at, width, count, hue, edges=[0,2]) {
      for (let i=0;i<count;i++) {
        const a=i/count, b=(i+1)/count;
        const light=72 + 12*Math.cos((a-.34)*2*pi);
        surface([at(a,-width),at(b,-width),at(b,width),at(a,width)],
          hue === null ? '#ffe3a1' : `hsl(${hue} 77% ${light}%)`, count===1 ? [0,1,2,3] : edges);
      }
    }
    if (mount) {
      const straw = (u,v) => [3*Math.cos(2*pi*u),v,3*Math.sin(2*pi*u)-3-82*(1-mount)];
      for (let y=-95;y<100;y+=10) {
        const rim = y === -95 ? [0] : y === 95 ? [2] : [];
        band((u,v)=>straw(u,y+v),5,16,215,rim);
      }
    }
    for (const sign of [-1,1]) {
      const length = sign<0 ? 130 : 250;
      const curl = n===2 ? (sign<0 ? ease(t,.04,.47) : ease(t,.5,.95)) : n>2 ? 1 : 0;
      const place = n===3 ? (sign<0 ? ease(t,.28,.59) : ease(t,.61,.92)) : n===4 ? 1 : 0;
      const cy = sign * (13 + separate*30 + mount*37);
      const lift = 22 * mount * (1-place);
      const strip = (u,v) => {
        const s=(u-.5)*length;
        if (!curl) return [s,cy+v,0];
        const radius=(length-10)/(2*pi*curl);
        return [radius*Math.sin(s/radius),cy+v,lift+radius*(1-Math.cos(s/radius))];
      };
      band(strip,12.5,curl ? 80 : 1,sign<0 ? 210 : 175);
      if (curl===1) band((u,v)=>strip(u*12/length,v).map((p,i)=>i===2?p+.6:p),12.8,5,null);
      if (place===1) {
        // Páska obepíná brčko zespodu a z obou stran přesahuje na papír.
        band((u,v)=>{
          const x=24*(u-.5);
          return [x,cy+v,Math.abs(x)<4 ? -7 : Math.abs(x)*.25-1.6];
        },9,24,null);
      }
    }
    parts.sort((a,b)=>a.depth-b.depth);
    for (const {points,color,edges} of parts) {
      ctx.beginPath();
      for (const p of points) ctx.lineTo(p[0],p[1]);
      ctx.closePath();
      ctx.fillStyle=color;
      ctx.fill();
      ctx.lineWidth=1;
      ctx.strokeStyle=color;
      ctx.stroke();
      if (edges.length) {
        ctx.beginPath();
        for (const i of edges) {
          ctx.moveTo(points[i][0],points[i][1]);
          ctx.lineTo(points[(i+1)%4][0],points[(i+1)%4][1]);
        }
        ctx.strokeStyle='#294369';
        ctx.stroke();
      }
    }
    if (turn || tilt) return;
    if (n===1) {
      for (const sign of [-1,1]) {
        const [x,y]=project([0,sign*(26+separate*30),0]);
        label(x,y+sign*17+5,sign<0 ? '13 cm' : '25 cm');
      }
      if (separate===1) dimension(project([65,-55.5,0]),project([65,-30.5,0]),'2,5 cm');
    }
    if (n===3 && mount===1) {
      for (const sign of [-1,1]) {
        const [x,y]=project([0,80*sign,0]);
        direction([x-18*sign,y+44],[x,y+9],-7*sign);
      }
      label(w/2,h/2+scale*65,'izolepa');
    }
    if (n===4 && t>.92) {
      const [x,y]=project([0,-100,0]);
      direction([x-33,y+32],[x+26,y+16],3);
      label(x-30,y+53,'směr letu');
    }
  }

  // Oblouková šipka spojuje výchozí bod s jeho polohou po složení.
  function direction([x, y], [u, v], bend) {
    const angle = Math.atan2(v - y, u - x);
    const cx = (x + u) / 2 - bend * Math.sin(angle);
    const cy = (y + v) / 2 + bend * Math.cos(angle);
    const end = Math.atan2(v - cy, u - cx);
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.quadraticCurveTo(cx, cy, u, v);
    for (const a of [end - .5, end + .5]) {
      ctx.moveTo(u, v);
      ctx.lineTo(u - 10 * Math.cos(a), v - 10 * Math.sin(a));
    }
    ctx.strokeStyle = '#ffffffce';
    ctx.lineWidth = 5;
    ctx.stroke();
    ctx.strokeStyle = '#1b2b4b';
    ctx.lineWidth = 2.4;
    ctx.stroke();
  }

  function drawFace({layers, side, point}, rotate, project) {
    const origin = rotate(point(0, 0));
    const delta = (x, y) => rotate(point(x, y)).map((v, i) => v - origin[i]);
    const [a, b, c] = delta(1, 0), [d, e, f] = delta(0, 1);
    // Normála plochy určuje viditelnou stranu i intenzitu světla zleva shora.
    const nz = (a * e - b * d) * side;
    const front = nz > 0;
    const light = (-.36 * (b*f - c*e) - .42 * (c*d - a*f) + .83 * (a*e - b*d)) * side * Math.sign(nz);
    const shade = Math.max(0, .84 - light);
    for (const [poly, back] of front ? layers : [...layers].reverse()) {
      const blue = front === back;
      const gradient = ctx.createLinearGradient(0, 0, canvas.clientWidth * .6, canvas.clientHeight);
      const color = l => `hsl(${blue ? 216 : 212} ${blue ? 84 : 55}% ${l - shade * 16}%)`;
      gradient.addColorStop(0, color(blue ? 92 : 100));
      gradient.addColorStop(1, color(blue ? 75 : 95));
      ctx.fillStyle = gradient;
      ctx.beginPath();
      for (const p of poly) ctx.lineTo(...project(point(...p)));
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = '#294369';
      ctx.lineWidth = 1.35;
      ctx.stroke();
    }
  }

  function dimension([x, y], [u, v], label) {
    const dir = x < canvas.clientWidth / 2 - 3 ? -1 : 1;
    const end = (dir < 0 ? Math.min(x, u) : Math.max(x, u)) + dir * (label === '1 cm' ? 42 : 26);
    ctx.strokeStyle = '#1b2b4b';
    ctx.lineWidth = 1.3;
    ctx.beginPath();
    ctx.moveTo(x, y); ctx.lineTo(end + 4 * dir, y);
    ctx.moveTo(u, v); ctx.lineTo(end + 4 * dir, v);
    ctx.moveTo(end, y); ctx.lineTo(end, v);
    ctx.stroke();
    ctx.font = 'bold 15px system-ui';
    ctx.fillStyle = '#1b2b4b';
    ctx.textAlign = 'center';
    const labelY = dir < 0 ? Math.max(y, v) + 20 : Math.min(y, v) - 9;
    ctx.fillText(label, Math.max(29, end), labelY);
  }

  const previous = find('.fold-prev'), next = find('.fold-next');
  const playback = find('.fold-play'), slider = find('input');
  const reset = find('.fold-reset'), enlarge = find('.fold-expand');
  const dialog = find('dialog');
  let frame = 0;
  function button(el, image, label) {
    el.innerHTML = image;
    el.title = label;
    el.setAttribute('aria-label', label);
  }
  function updateView() {
    slider.value = Math.round(progress * 1000);
    slider.setAttribute('aria-valuetext', Math.round(progress * 100) + ' %');
    if (!frame) {
      if (progress === 1) button(playback, replay, 'Zopakovat krok');
      else button(playback, play, 'Přehrát krok');
    }
    reset.hidden = !turn && !tilt;
    draw();
  }
  function stop() {
    cancelAnimationFrame(frame);
    frame = 0;
  }
  function run() {
    if (progress === 1) progress = 0;
    const duration = steps[actions[step]][2];
    let start;
    button(playback, pause, 'Pozastavit');
    function tick(now) {
      // Čas počítáme až od prvního vykresleného snímku.
      start ??= now - progress * duration;
      progress = Math.max(0, Math.min(1, (now - start) / duration));
      frame = progress < 1 ? requestAnimationFrame(tick) : 0;
      updateView();
    }
    frame = requestAnimationFrame(tick);
  }
  function show(index) {
    stop();
    captions[step].setAttribute('aria-hidden', 'true');
    step = index;
    turn = tilt = 0;
    captions[step].removeAttribute('aria-hidden');
    find('.fold-bar strong').innerHTML = step ? `Krok ${step} ze ${last}` :
      icon('M12 2 3 7v10l9 5 9-5V7L12 2ZM3 7l9 5 9-5M12 12v10') + '3D návod';
    player.classList.toggle('fold-intro', step === 0);
    next.innerHTML = step === last ? 'Od začátku' + replay : (step ? 'Další' : 'Začít') + arrow;
    // Úvod je statický, každý krok spouští uživatel tlačítkem.
    progress = 0;
    if (step) run();
    updateView();
  }
  next.onclick = () => show(step === last ? 1 : step + 1);
  previous.onclick = () => {
    show(step - 1);
    if (!step) next.focus({preventScroll: true});
  };
  playback.onclick = () => {
    if (frame) stop();
    else run();
    updateView();
  };
  slider.oninput = () => {
    stop();
    progress = Number(slider.value) / 1000;
    updateView();
  };
  reset.onclick = () => {
    turn = tilt = 0;
    updateView();
    canvas.focus({preventScroll: true});
  };
  function orbit(x, y) {
    turn -= x;
    tilt += y;
    reset.hidden = false;
    draw();
  }
  let drag;
  canvas.onpointerdown = e => {
    if (!e.isPrimary || e.button !== 0) return;
    canvas.setPointerCapture(e.pointerId);
    drag = e;
  };
  canvas.onpointermove = e => {
    if (!drag || drag.pointerId !== e.pointerId) return;
    orbit((e.clientX - drag.clientX) * .55, (drag.clientY - e.clientY) * .55);
    drag = e;
  };
  canvas.onlostpointercapture = () => { drag = null; };
  canvas.onkeydown = e => {
    const move = {ArrowLeft: [-10, 0], ArrowRight: [10, 0], ArrowUp: [0, 10], ArrowDown: [0, -10]}[e.key];
    if (move) { e.preventDefault(); orbit(...move); }
  };
  button(enlarge, expand, 'Zvětšit návod');
  enlarge.hidden = !dialog.showModal;
  enlarge.onclick = () => {
    if (dialog.open) return closeDialog();
    box.style.minHeight = box.offsetHeight + 'px';
    dialog.append(player);
    button(enlarge, icon('M6 6l12 12M6 18 18 6'), 'Zavřít zvětšený návod');
    dialog.showModal();
    enlarge.focus();
  };
  function closeDialog() {
    dialog.close();
    box.prepend(player);
    box.style.minHeight = '';
    button(enlarge, expand, 'Zvětšit návod');
    enlarge.focus({preventScroll: true});
  }
  dialog.oncancel = e => { e.preventDefault(); closeDialog(); };
  box.hidden = false;
  show(0);
  new ResizeObserver(draw).observe(canvas);
});
