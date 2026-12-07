// Podložka pod motor vibrobota (karta 05): rámeček se zaoblenými rohy a příčkou uprostřed (uzavřené E),
// lepí se tavnou pistolí na hřbet kartáče, motor na ni.
// Zvedá motor, aby se excentr se šroubkem točil volně nad kartáčem.
// Tisk naležato, bez podpěr. Jeden kus, nebo celá deska najednou:
//   openscad -o podlozka.stl podlozka.scad
//   openscad -D 'pocet=20' -o podlozka_20ks.stl podlozka.scad

sirka    = 15;     // napříč motorem
delka    = 25;     // podél motoru (tělo motoru je dlouhé 27 mm)
vyska    = 5;      // o kolik se motor zvedne
zaobleni = 2;      // poloměr svislých rohů
stena    = 3;      // šířka okraje a prostřední příčky
okno_r   = 1;      // poloměr rohů v otvorech
srazeni  = 0.4;    // zkosení spodní hrany proti rozplácnuté první vrstvě (elephant's foot)

pocet    = 1;      // kolik kusů na desku
v_rade   = 5;      // kolik kusů vedle sebe
mezera   = 5;      // mezera mezi kusy na desce

$fn = 48;

module obrys(zmenseni = 0) {
    offset(r = zaobleni) offset(delta = -zaobleni - zmenseni) square([delka, sirka]);
}

// dva otvory, mezi nimi příčka podél celé délky (zleva doprava)
okno_w = (sirka - 3 * stena) / 2;
module okno(y, rozsireni = 0) {
    translate([stena, y])
        offset(r = okno_r + rozsireni) offset(delta = -okno_r) square([delka - 2 * stena, okno_w]);
}

module podlozka() {
    difference() {
        hull() {
            linear_extrude(0.01) obrys(srazeni);
            translate([0, 0, srazeni]) linear_extrude(vyska - srazeni) obrys();
        }
        for (y = [stena, 2 * stena + okno_w]) {
            translate([0, 0, -1]) linear_extrude(vyska + 2) okno(y);
            // otvor dole rozšířený o zkosení, každý zvlášť, ať příčka zůstane celá
            hull() {
                translate([0, 0, -0.01]) linear_extrude(0.01) okno(y, srazeni);
                linear_extrude(srazeni) okno(y);
            }
        }
    }
}

for (i = [0 : pocet - 1])
    translate([(i % v_rade) * (delka + mezera), floor(i / v_rade) * (sirka + mezera), 0]) podlozka();
