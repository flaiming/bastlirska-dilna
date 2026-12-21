# 20 Katapult ze špejlí a gumiček

**Stav:** návrh; prototyp nepostaven. Rozměry jsou spočítané na papíře, ověřit na prototypu před lekcí.  
**Pro koho:** 3.–5. třída; skupina A 9 dětí, skupina B 8 dětí, obvykle chybí 1–2  
**Délka:** přibližně 120 minut  
**Kdy:** termín upřesníme, po vlaštovkách (karta 21)  
**Co si děti odnesou:** vlastní katapult se spouští z kolíčku a provázku (bez střeliva, kuličky si udělají doma z papíru nebo alobalu)

## Cíl a princip

Každé dítě postaví malý katapult s ramenem na ose a gumičkou jako pružinou. Pak střílí papírové a alobalové „sněhové koule“ do kelímků.

Hlavní poznatek: **natažená gumička je zásobárna energie, stejně jako u autíčka.** Čím víc gumičku natáhnu, tím dál to letí. Na konci si děti zkusí změnit vždy jen jednu věc: počet gumiček, jak daleko rameno stáhnou, lehkou nebo těžší kuličku.

Proč rameno zastaví příčka: když se rameno zastaví, kulička letí dál tím směrem, kterým se víčko zrovna pohybovalo. Příčka zastaví rameno ještě nakloněné dozadu, víčko se v tu chvíli pohybuje šikmo nahoru a dopředu, a tak letí i kulička. Kdyby se rameno zastavilo až svisle, víčko by se pohybovalo vodorovně a kulička by letěla rovně nebo k zemi.

## Konstrukce

Nákresy jsou ve `verejny-web/nakresy.py` (do lekce se vloží řádkem `{{nakres jmeno}}`):

- `katapult-ram`: rozložený pruh na rám s ohyby a otvory;
- `katapult`: z boku v klidu, popsané díly;
- `katapult-strela`: z boku natažený, provázek v kolíčku, kam se rameno švihne a kudy letí kulička;
- `katapult-shora`: shora natažený.

Výchozí návrh, ověřit na prototypu:

- **Základna:** pevná vlnitá lepenka 30 × 8 cm. Dlouhá část za osou je kvůli natažení ramene a kolíčku vzadu.
- **Rám:** jeden pruh vlnité lepenky 32 × 12 cm, ohnutý do tvaru U (strany 12 cm, dno 8 cm, strany zase 12 cm). Dno U se přilepí tavnou pistolí na základnu 2 cm od předního okraje. Obě strany pak stojí jako bočnice 12 × 12 cm. Ohyby jdou nejlíp podél vlnek lepenky. Proti dvěma samostatně lepeným bočnicím má U jeden lepený spoj místo dvou, je pevnější a otvory v obou stranách propíchne vedoucí najednou, takže lícují.
- **Otvory v bočnicích** (propíchne vedoucí, obě strany najednou):
  - **osa:** 3 cm od předního okraje bočnice a 3 cm nad základnou;
  - **příčka:** o 7 cm dál dozadu a 10 cm nad základnou, tedy 2 cm od zadního a 2 cm od horního okraje bočnice. Rameno se o ni zastaví nakloněné asi 45° dozadu.
- **Osa a příčka:** jedna špejle rozpůlená na dva kusy po 10 cm. Prostrčí se otvory napříč přes obě bočnice; drží v otvorech, nelepí se.
- **Rameno:** 2 špejle vedle sebe omotané papírovou páskou, délka 16 cm. Na jednom konci napříč kousek brčka 6 cm (skoro celá šířka mezi bočnicemi, ať rameno nejezdí do stran), přilepený tavnou pistolí a přelepený páskou. Brčkem prochází osa, rameno se na ní volně otáčí. Na druhém konci, 15 cm od osy, přilepené víčko jako miska.
- **Gumička:** smyčka přes příčku a přes rameno 7 cm od osy. Aby po rameni neklouzala, přelepí se na rameni páskou, nebo se nad ni přilepí napříč kousek špejle 1,5 cm (stejný trik jako zarážka u autíčka). Výpočet: v klidu má gumička mezi ramenem a příčkou asi 3 cm, natažená asi 8 cm. Proto **gumička 30 mm** (v klidu tak akorát napnutá), nebo 60 mm omotaná dvakrát.
- **Spoušť: dřevěný kolíček na prádlo a provázek.** Kolíček leží naležato vzadu na základně uprostřed, čelistmi dopředu, spodní půlka přilepená tavnou pistolí; čelisti asi 2 cm za koncem nataženého ramene (místo vyznačí vedoucí fixou podle prototypu). Na konec ramene pod víčkem se uváže provázek asi 10 cm a uzel se přelepí páskou. **Natažení:** stáhnout rameno dolů, zmáčknout kolíček, vložit do čelistí volný konec provázku asi 1 cm a kolíček pustit. Pak vložit kuličku do víčka, namířit a **zmáčknout kolíček: provázek vyklouzne a katapult vystřelí.**
  - **Proč provázek, a ne konec ramene přímo v kolíčku:** rameno se po puštění otáčí nahoru, takže by narazilo do horní čelisti, která se zmáčknutím zvedne jen o pár milimetrů. Provázek vyklouzne z čelistí dopředu a rameno má volnou cestu.
  - **Bonus k pokusům:** podle toho, kde se provázek sevře, je rameno natažené víc nebo míň, a pokaždé stejně. Dá se tak spravedlivě porovnat „napůl“ a „úplně“.
- **Střelivo:** kuličky ze zmačkaného papíru (bílý papír jako sněhová koule) a z alobalu, velikost asi 2–3 cm.

Lepené spoje na dítě: rám na základnu, kolíček na základnu, brčko na rameno, víčko na rameno, případně zarážka gumičky. To je 4–5 spojů, zhruba jako u autíčka.

## Příprava vedoucího

**Prototyp doma (povinně, pondělí večer):** postavit jeden katapult ze stejného kartonu, špejlí, gumiček a stejnou tavnou pistolí, jakou budou mít děti. Ověřit a zapsat sem:

1. **Pevnost:** nepovolí po natažení U-rám, spoj brčka s ramenem nebo otvory v kartonu? Otvory se nesmí roztrhnout.
2. **Gumička:** stačí jedna 30 mm, nebo je potřeba 60 mm dvakrát omotaná, případně dvě gumičky?
3. **Let:** letí kulička šikmo nahoru? Jak daleko doletí papírová a alobalová (cíl: aspoň 2 m)? Kdyby letěla moc ploše nebo moc strmě, posunout otvor příčky a novou polohu zapsat.
4. **Pyramida:** shodí alobalová kulička z 1,5 m pyramidu z kelímků?
5. **Čas:** kolik trvá stavba, když jsou díly předem nachystané. Dítě by mělo stihnout do 40 minut.
6. **Osa a příčka nevypadávají:** jsou to nelepené kousky špejle přes rám široký asi 8 cm. Když se při střelbě vysouvají, kapka lepidla nebo omotaná páska na koncích zvenku.
7. **Kolíček a provázek:** udrží sevřený provázek natažené rameno? Vyklouzne provázek po zmáčknutí hned a nezachytí se? Nevytrhne gumička kolíček ze základny? Zapsat, kde přesně má kolíček na základně být a jak dlouhý provázek.
8. **Skutečné míry:** změřit délku špejlí (rozpůlení na 10 cm počítá se špejlí 20 cm) a délku gumičky „30 mm“ naplocho. Když je o hodně delší než 3 cm, bude v klidu volná a je potřeba ji omotat dvakrát.

Otvory do všech 20 rámů propíchnout **až po prototypu**, když je jasné, kde mají být.

**Před lekcí nachystat pro 20 sad:**

- Základny 30 × 8 cm a pruhy 32 × 12 cm na rám, předřezané. Na základně fixou místo pro rám a pro kolíček. Na pruhu fixou čáry ohybů (12 / 8 / 12 cm) a čáry naříznout nožem jen do půlky kartonu, aby šly ohnout.
- Otvory: pruh ohnout do U, sevřít a propíchnout obě strany najednou šídlem nebo špejlí. Pro rychlost si udělat šablonu z jednoho pruhu.
- Špejle: 1 rozpůlená (osa a příčka) a 2 zkrácené na 16 cm na rameno. Ostré konce zastřihnout.
- Brčka nastříhat na kousky 6 cm.
- Na zem lepicí páskou střeleckou čáru, 1,5 m a 2,5 m před ní kelímky jako terče.
- Kousky papíru a alobalu na kuličky.

## Materiál a nákup

Spotřební na dítě (jde domů), počítáno 18 dětí a 2 rezervy, tedy 20 sad. **Sklad ověřit**: v nákupním základu jsou špejle, brčka a víčka jen jako zbytky po autíčkách bez počtu.

| Položka | Na dítě | Celkem | Koupit / zajistit / skladem | Poznámka |
| --- | ---: | ---: | --- | --- |
| Pevná vlnitá lepenka 30 × 8 cm (základna) | 1 | 20 | Ověřit sklad, jinak z krabic | Předřezat |
| Pevná vlnitá lepenka 32 × 12 cm (rám) | 1 | 20 | Ověřit sklad, jinak z krabic | Předřezat, naříznout ohyby, propíchnout |
| Špejle | 3 | 60 + 10 rezerva | Ověřit sklad (zbytky po autíčkách) | Při nedostatku dokoupit v supermarketu |
| Brčko, kousek 6 cm | 1 | 20 | Ověřit sklad (zbytky po autíčkách) | Vnitřní průměr větší než špejle, ověřeno u autíček |
| Víčko od PET lahve | 1 | 20 | Ověřit sklad, jinak nasbírat | Nemusí být provrtané |
| Dřevěný kolíček na prádlo | 1 | 20 | Koupit (supermarket, drogerie), pár je doma | Spoušť; dřevěný, na něm tavné lepidlo drží líp než na plastu |
| Provázek, kousek 10 cm | 1 | 20 | Skladem (klubko) | Nastříhat předem |
| Gumička 30 mm | 1–2 | 40 | Skladem (hodně po autíčkách) | Podle prototypu případně 60 mm |
| Papírová páska | – | 1 role | Skladem | Rameno a zajištění gumičky |
| Tavné lepidlo | – | několik tyčinek | Skladem | |
| Papír a alobal na kuličky | – | – | Papír ze školy, alobal z domu | |

**Vratné vybavení:** 3 školní tavné pistole a Parkside vedoucího na horkém stole, kelímky jako terče (skladem 30), lepicí páska na střeleckou čáru, svinovací metr, nůžky na dodatečné úpravy.

## Postup lekce

| Čas | Co dělají děti a vedoucí |
| --- | --- |
| 0–10 min | **Ukázka:** vedoucí vystřelí z hotového katapultu. Otázka: odkud se bere síla? (Natažená gumička, jako u autíčka.) Pravidla střelby: jen papír a alobal, jen od čáry, nikdy na lidi. |
| 10–25 min | **Rám a kolíček:** každý ohne pruh do U a u horkého stolu ho přilepí na základnu, vzadu na vyznačené místo přilepí kolíček. Prostrčí osu a příčku otvory a zkusí, jestli drží. |
| 25–45 min | **Rameno:** 2 špejle omotat páskou, přilepit brčko na jeden konec a víčko na druhý. Osu vytáhnout, navléknout na ni brčko ramene a zase prostrčit. |
| 45–55 min | **Gumička a spoušť:** smyčka přes příčku a rameno, zajistit páskou. Uvázat provázek, natáhnout, sevřít ho v kolíčku a zmáčknout: první zkušební výstřely na stole s papírovou kuličkou. Vedoucí obchází a opravuje. |
| 55–85 min | **Zkoušíme jednu změnu:** papírová, nebo alobalová kulička? Jedna, nebo dvě gumičky? Rameno stáhnout napůl, nebo úplně? Každý zkusí aspoň dvě věci a změří dostřel metrem nebo počítá dlaždice. |
| 85–110 min | **Sněhová bitva:** soutěž od čáry. Trefa do kelímku a shození kelímkové pyramidy. Vždy střílí jeden, ostatní stojí za čárou. |
| 110–120 min | Úklid, kuličky posbírat. Krátce: co pomohlo dostřelu a co ne? |

## Tipy při stavbě a když to nefunguje

- **Rameno se netočí:** brčko je přilepené až na kraji, nebo se lepidlo dostalo do brčka. Osa se musí v brčku točit volně.
- **Rameno se otáčí, ale kulička spadne hned za katapult:** gumička je volná. Omotat ji dvakrát, nebo přidat druhou.
- **Kulička letí ke stropu a zpátky:** rameno se zastaví moc nakloněné dozadu. Brčko přilepené pod úhlem nebo vyhnutá příčka; zkontrolovat, že rameno v klidu leží na příčce.
- **Kulička letí do země:** rameno přeletí přes příčku, nebo se zastaví až svisle. Příčka musí být za ramenem a gumička přes ni.
- **Kolíček nedrží:** provázek je v čelistech málo hluboko. Vložit ho hlouběji, nebo na něm udělat uzlík těsně před čelistmi (uzlík pak nesmí být uvnitř, jinak provázek nevyklouzne).
- **Provázek se zachytí a rameno nevystřelí:** volný konec je moc dlouhý a vede za kolíčkem. Zkrátit tak, aby z čelistí vzadu nečouhal.
- **Kolíček se utrhne ze základny:** lepidla bylo málo nebo jen na kraji. Přilepit znovu po celé spodní půlce.
- **Rám se ohýbá:** přidat kapku lepidla do rohů U, nebo do U zevnitř vlepit kartonový trojúhelník.
- **Otvor v kartonu se roztrhne:** prostrčit osu o kousek vedle, nebo na bočnici přilepit kousek kartonu a otvor udělat znovu.
- **Snazší varianta:** vedoucí přilepí rám na základnu předem; dítě staví jen rameno a gumičku.
- **Rozšíření:** hledat, ze které vzdálenosti se trefí nejvíckrát; zapsat si dostřel s 1 a 2 gumičkami; ozdobit katapult jako hrad.

## Bezpečnost

- Střílet jen kuličky z papíru a alobalu, žádné kamínky, korálky ani víčka.
- Natažený katapult v kolíčku je nabitý: natahovat a nabíjet jen u střelecké čáry, mířit dopředu, kuličku vkládat až po sevření provázku v kolíčku. Při natahování nemít obličej nad ramenem.
- Nikdy nemířit na lidi a na obličej. Střílí se jen od čáry jedním směrem a nikdo nestojí před čárou. Kuličky se sbírají, až všichni dostřílí.
- Ostré konce špejlí zastřihnout.
- Tavné pistole: děti lepí samy (ze školy jsou zvyklé), ale jen u horkého stolu vedle vedoucího. Pistole vždy zpět do stojánku, nesahat na trysku ani na čerstvé lepidlo, při popálení chladit pod studenou tekoucí vodou.
- Naříznutí ohybů a propíchnutí otvorů dělá vedoucí předem.

## Inspirace a zdroje

- [NUSTEM – Mini Mangonel](https://nustem.uk/activity/mini-mangonel/): katapult z papírového kelímku, kartonu, lžičky a jedné gumičky natažené kolem kelímku a lžičky. Uvádí dostřel kolem 4 m za půl hodiny ladění a tipy: víc napnutá gumička dává víc síly, měří se, kam kulička poprvé dopadne. Kam přesně gumička vede a co zastaví rameno, stránka nepopisuje.
- [Storm the Castle – Cardboard catapult](https://stormthecastle.com/catapult/how-to-make-a-catapult-out-of-cardboard.htm): rám z kartonu s příčkou nahoře a ramenem na tužce jako ose. Rozměry ani uchycení gumičky přesně neuvádí.

**Co je naše:** spoušť z kolíčku a provázku, poloha příčky jako zarážky, uchycení gumičky mezi ramenem a příčkou a všechny rozměry jsou spočítané na papíře, ne převzaté. Rameno na ose v brčku je z autíčka, které děti znají. Ověří to až prototyp.

## Po lekci

- První skupina: doplnit.
- Prototyp: doplnit, co se změnilo proti návrhu (gumička, poloha příčky, čas stavby).
