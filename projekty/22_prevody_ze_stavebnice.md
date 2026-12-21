# 22 Převody a jeřáb: rychle, nebo silně?

**Stav:** návrh. Jeřáb s klikou bez převodu už vedoucí doma postavil, naviják s převodem zatím ne. Převody a vzdálenosti děr jsou spočítané z 3D modelů, ověřit doma před lekcí.  
**Pro koho:** 3.–5. třída; skupina A 9 dětí, skupina B 8 dětí, obvykle chybí 1–2; pracuje se ve dvojicích, při lichém počtu jedna trojice  
**Délka:** přibližně 120 minut  
**Kdy:** termín upřesníme; může být záloha, kdyby nebyl hotový [katapult](20_katapult.md)  
**Co si děti odnesou:** nic, stavebnice je vratná. Na památku fotka vlastního stroje, případně jedno vytištěné malé kolečko.

## Cíl a princip

Lekce bez pájení, bez lepení a bez nákupu. Staví se z 3D tištěné stavebnice [Connect-a-Beam](https://github.com/flaiming/Connect-a-Beam), kterou má vedoucí doma.

Hlavní poznatek: **převod umí buď zrychlit, nebo přidat sílu, ale ne obojí najednou.** Když točím malým kolem a ono velkým, jde to lehce, ale pomalu. Když to otočím, jde to rychle, ale ztuha. Děti to mají ucítit v ruce, nic se nepočítá na papíře. Přirovnání: lehký a těžký převod na kole.

Na konci z navijáku vznikne **jeřáb**.

Druhý poznatek: **dvě kola, která do sebe zapadají, se točí každé na jinou stranu.**

## Co je potřeba vědět o dílech

Změřeno na modelech ze stavebnice, rozteč děr je 2 cm:

| Kolo | Zubů |
| --- | ---: |
| malé (`gear_sm`) | 12 |
| velké (`gear_md`) | 36 |

Převod malé : velké je tedy přesně **1 : 3**. Kola do sebe zapadnou, když jsou jejich osy takhle daleko:

| Dvojice | Osy od sebe |
| --- | --- |
| malé + malé | o 1 díru |
| malé + velké | o 2 díry |
| velké + velké | o 3 díry |

- **Kolo, které točí osou:** má ve středu díru se dvěma rovnými stěnami (`fix`) a osa je taky zploštělá. Kolo s kulatou dírou (`not_fixed`) se na ose protáčí a sílu nepřenese. Před lekcí je od sebe oddělit.
- **Nosníky mají díry kulaté**, osa se v nich volně točí.
- **Žluté kladky se na ose protáčejí.** Patří na špičku ramene jeřábu. Jako buben navijáku se nehodí, provázek se navíjí přímo na osu.
- **Klika:** krátký nosník nasazený napříč na konec osy a v něm spojka jako držadlo, stejně jako na domácím jeřábu. Držadlo je asi 2 cm od osy.

## Co se staví

### 1. Kola na stole

Nosník leží na stole, do něj se shora zacvaknou spojky a na ně ozubená kola. Žádný rám. Jeden zub každého kola se označí kouskem barevné pásky.

- Malé a velké kolo o 2 díry od sebe.
- Potom přidat druhé velké kolo o 3 díry dál: malé, velké, velké.

### 2. Naviják

- **Rám:** dva rovné nosníky o 10–12 dírách vedle sebe, mezi nimi na zadním konci dva příčné nosníky o 3 dírách. Vnitřní šířka je 6 cm.
- **Osy:** dvě zploštělé tyče dlouhé asi 14 cm, prostrčené oběma nosníky. Přední ve 2. díře, zadní ve 4. díře. Proti vyklouznutí mají na koncích zarážky (`rod_spacer`) zajištěné šroubkem skrz zarážku a osu.
- **Kola uvnitř rámu:** na přední ose velké, na zadní malé, obě s `fix` dírou.
- **Na stole:** rám přečnívá přes hranu stolu prvními 5 dírami, protože velké kolo je vyšší než nosník a o stůl by drhlo. Jeden z dvojice drží zadní konec rukou na stole, druhý točí.
- **Provázek:** provléct otvorem v ose, zavázat a nechat viset dolů. Na konci je PET lahev s vodou.

Porovnávají se dvě zapojení, přehazuje se jen klika a provázek:

| | Klika na | Provázek na | Na zvednutí o 30 cm | Jak to jde |
| --- | --- | --- | --- | --- |
| **Silák** | malém kole | ose velkého kola | asi 26 otáček kliky | lehce a pomalu |
| **Rychlík** | velkém kole | ose malého kola | asi 3 otáčky kliky | rychle a ztuha |

Počty otáček jsou spočítané (jedna otočka osy navine asi 3,5 cm). Na klice by měl být rozdíl v síle asi devítinásobný, tření ho trochu změní.

### 3. Jeřáb

Dvě dvojice se spojí: jedna má na starosti naviják, druhá rameno. Vzor je domácí jeřáb vedoucího:

- **Základna** z nosníků leží na stole.
- **Rameno:** dva dlouhé nosníky vedle sebe, šikmo asi 45°, zezadu podepřené vzpěrou do trojúhelníku (trojúhelník děti znají z věží ze špaget). Na špičce mezi nimi je žlutá kladka.
- **Naviják vzadu na základně.** Provázek vede z osy navijáku přes kladku a dolů přes hranu stolu k háčku.
- **Podložit naviják:** domácí jeřáb převod nemá. S velkým ozubeným kolem musí být osa víc než 3,2 cm nad stolem, takže pod rám navijáku přijdou dvě vrstvy nosníků.
- **Protizávaží:** když se jeřáb začne převracet dopředu, přidá se dozadu na základnu lahev s vodou.

## Příprava vedoucího

**Prototyp doma (povinně):** postavit oba stroje a zapsat sem:

1. **Vzdálenosti:** zapadají kola o 2 a o 3 díry opravdu hladce?
2. **Naviják:** kolik unese, než začnou přeskakovat zuby, prohýbat se osy nebo povolí spojky? Podle toho určit největší náklad pro děti.
3. **Klika:** neprotočí se na ose, když je na provázku těžká lahev? Zapsat, jakou spojkou je na ose upevněná.
4. **Osy:** stačí délka 14 cm? Které díly na ose potřebují šroubek, jaký a kolik jich je na jeden naviják?
5. **Kola na stole:** točí se kolo volně na spojce zacvaknuté v ležícím nosníku?
6. **Jeřáb s převodem:** vejde se na něj naviják s velkým kolem? Kolik zvedne, než se převrhne, bez protizávaží a s ním?
7. **Čas:** jak dlouho trvá rám navijáku a jak dlouho rameno jeřábu. Naviják by měl být do 25 minut, rameno do 20.

**Spočítat díly** podle tabulky níže. Z fotky krabice je vidět asi 10 velkých ozubených kol, ale jen 5–6 volných malých, takže nejspíš rozhodnou **malá kola a osy**. Co chybí, dotisknout.

**Nachystat** pro každou dvojici krabičku nebo sáček se základní sadou, zbytek dílů nechat uprostřed na výzvu. Postavit jeden vzorový naviják a přinést domácí jeřáb, děti je okoukají místo návodu.

## Materiál a nákup

Nic se nekupuje. Vše je vratné, počítáno 5 sad: 4 pro děti a 1 vzorová nebo náhradní.

| Položka | Na dvojici | Celkem | Koupit / zajistit / skladem | Poznámka |
| --- | ---: | ---: | --- | --- |
| Malé ozubené kolo, `fix` | 1 | 5 | Spočítat | Na výzvu 1 : 9 ještě 1 navíc na stroj |
| Velké ozubené kolo, `fix` | 2 | 10 | Spočítat | Druhé je na pokus se třemi koly |
| Zploštělá osa asi 14 cm | 2 | 10 | Spočítat, dotisknout | V modelu `part_type = "rod"`, `rod_length = 140` |
| Zarážka na osu | 4 | 20 | Spočítat | `rod_spacer` |
| Šroubky na zajištění dílů na ose | asi 4 | 20 + rezerva | Spočítat | Otvory v modelu mají 4 mm; velikost a počet podle prototypu |
| Šroubovák | 1 | 5 | Ověřit sklad | Podle hlavy šroubků |
| Krátký nosník (klika) | 1 | 5 | Spočítat | 2 díry |
| Žlutá kladka | – | 3 | Na fotce vidět 2 | 1 na jeřáb, `wheel_zipline` |
| Rovný nosník, 10–12 děr | 2 | 10 | Spočítat | Obě bočnice stejně dlouhé |
| Nosníky na rameno, vzpěru a základnu | – | na 2 jeřáby + vzor | Spočítat podle domácího jeřábu | Dlouhé na rameno, kratší na základnu |
| Rovný nosník, 3 díry | 2 | 10 | Spočítat | S dírami i na koncích, ne zaoblený |
| Spojky | asi 10 | 50 | Skladem, hodně | |
| Provázek asi 1 m | 1 | 5 | Skladem (klubko) | |
| PET lahev 0,5 l a 1,5 l | 1 | 5 + 2 | Z domu | Náklad, přidává se voda |
| Barevná páska | – | 1 role | Ověřit sklad | Označení zubu |

**Jen na ukázku:** diferenciál, ozubený hřeben, motorek s převodovkou a malým kolem.

## Postup lekce

| Čas | Co dělají děti a vedoucí |
| --- | --- |
| 0–10 min | **Ukázka:** vedoucí zvedne domácím jeřábem náklad. Otázka: kde jste už viděli ozubená kola? (Jízdní kolo, hodiny, ruční šlehač.) Ukázat, jak se díly zacvaknou a jak se zase rozpojí. |
| 10–30 min | **Kola na stole:** malé a velké kolo. Nejdřív tipnout, pak počítat: kolikrát otočím malým, než se velké otočí jednou? Na kterou stranu se točí? Přidat třetí kolo a znovu tipnout směr posledního. |
| 30–55 min | **Stavba navijáku** podle vzoru. Vedoucí obchází a kontroluje, že se osy volně točí. |
| 55–75 min | **Silák a rychlík:** zvednout půllitrovou lahev oběma způsoby. Oba z dvojice si zatočí. Co je rychlejší? Co jde lehčeji? |
| 75–105 min | **Z navijáku jeřáb:** dvě dvojice se spojí a přidají základnu, rameno a kladku. Potom zkouška: kolik jeřáb zvedne, než se začne převracet? Pomůže protizávaží? Náklad jen do hranice podle prototypu. Kdo nestihne rameno, soutěží se samotným navijákem. |
| 105–120 min | **Ukázka** motorku a diferenciálu, 5 minut. Vyfotit stroje, rozebrat a roztřídit díly do krabiček, spočítat ozubená kola a šroubky. |

## Tipy při stavbě a když to nefunguje

- **Kolo se točí, ale osa stojí:** kolo má kulatou díru. Vyměnit za `fix`.
- **Díl na ose se posouvá nebo protáčí:** chybí šroubek, nebo je povolený.
- **Jde to ztuha i bez nákladu:** zarážky nebo klika drhnou o nosník, nebo bočnice nejsou rovnoběžné. Nechat na ose milimetr vůle.
- **Zuby přeskakují:** osy jsou o díru vedle, nebo se rozjíždí rám. Zkontrolovat obě bočnice a příčky.
- **Provázek se na ose protáčí:** není provlečený otvorem v ose.
- **Velké kolo drhne o stůl:** rám víc vysunout přes hranu.
- **Jeřáb se převrací:** přidat protizávaží dozadu, nebo rameno postavit strměji.
- **Rozdíl není cítit:** lahev je moc lehká, přidat vodu.
- **Snazší varianta:** rám dostane dvojice hotový a přidá jen osy, kola a provázek.
- **Rozšíření:** dva převody za sebou. Na prostřední ose je velké kolo z prvního převodu a malé kolo druhého; jedna otočka na konci potřebuje 9 otoček kliky.
- **Místo jeřábu lanovka:** provázek napnutý šikmo mezi dvěma židlemi, po něm jede kabinka zavěšená na žluté kladce. Nahoru ji táhne naviják druhým provázkem, dolů sjede sama. Hodí se pro dvojici, která je s navijákem hotová dřív.

## Bezpečnost

- Pod zavěšený náklad nikdo nedává nohy ani ruce. Pod lahev dát krabici nebo složenou mikinu.
- Lahve pevně zavřít, voda nesmí k zásuvkám ani k motorku.
- Prsty a vlasy nepatří mezi zuby kol, hlavně když druhý točí klikou.
- Motorek zapojuje jen vedoucí.
- Prasklý díl má ostré hrany, vyřadit.

## Inspirace a zdroje

- [Connect-a-Beam](https://github.com/flaiming/Connect-a-Beam): vlastní stavebnice vedoucího, modely ke stažení a tisku.

**Co je naše:** celá lekce i oba stroje. Jeřáb s klikou vedoucí postavil, počty zubů a rozteče jsou změřené z modelů, naviják s převodem je zatím jen navržený na papíře.

## Navazuje

Motorové autíčko (téma 08): stejný převod, jen místo kliky motorek. V krabici jsou dva žluté motorky s převodovkou v držáku do stavebnice. Motorky z vibrobota se na to nehodí, nemají převodovku a mají jinou hřídel.

**Auto s odpruženou nápravou:** kola na výkyvném rameni, které drží gumičky. Samostatná stavba, nejlíp spojit s motorovým autíčkem. Pokus: přejet stejnou překážku s gumičkami a s nápravou napevno a sledovat, jestli náklad nespadne.

## Po lekci

- Prototyp: doplnit největší náklad, délku os a čas stavby.
- První skupina: doplnit.
