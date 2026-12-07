// Podložka pod motor vibrobota (karta 05): plný kvádr se zaoblenými rohy,
// lepí se tavnou pistolí na hřbet kartáče, motor na ni.
// Zvedá motor, aby se excentr se šroubkem točil volně nad kartáčem.
// Verze s otvory (rámeček s příčkou) nemá smysl, ušetří jen pár gramů (7. 12. 2026).
// Tisk naležato, bez podpěr. Jeden kus, nebo celá deska najednou:
//   openscad -o podlozka.stl podlozka.scad
//   openscad -D 'pocet=20' -o podlozka_20ks.stl podlozka.scad

sirka    = 15;     // napříč motorem
delka    = 25;     // podél motoru (tělo motoru je dlouhé 27 mm)
vyska    = 5;      // o kolik se motor zvedne
zaobleni = 2;      // poloměr svislých rohů
srazeni  = 0.4;    // zkosení spodní hrany proti rozplácnuté první vrstvě (elephant's foot)

pocet    = 1;      // kolik kusů na desku
v_rade   = 5;      // kolik kusů vedle sebe
mezera   = 5;      // mezera mezi kusy na desce

$fn = 48;

module obrys(zmenseni = 0) {
    offset(r = zaobleni) offset(delta = -zaobleni - zmenseni) square([delka, sirka]);
}

module podlozka() {
    hull() {
        linear_extrude(0.01) obrys(srazeni);
        translate([0, 0, srazeni]) linear_extrude(vyska - srazeni) obrys();
    }
}

for (i = [0 : pocet - 1])
    translate([(i % v_rade) * (delka + mezera), floor(i / v_rade) * (sirka + mezera), 0]) podlozka();
