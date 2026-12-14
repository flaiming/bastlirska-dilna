// Excentr pro vibrobota (karta 05): kolečko s nábojem, nalisuje se na hřídel 2 mm motoru z Dratek.cz.
// Po obvodu jsou otvory pro různé šroubky (samořezně do plastu). Šroubek v jednom otvoru = závaží mimo osu.
// Dva šroubky naproti sobě se vyruší a robot skoro netřese.
// Tisk z PETG, ne z PLA: motor se hřeje, PLA u hřídele změkne a excentr odpadává (8. 12. 2026).
// Tisk kolečkem dolů, náboj nahoru, bez podpěr. Dvě velikosti, každá s otvorem pro hřídel 2,10–2,30 mm
// (hřídele motorů se liší, volný excentr se vymění za těsnější):
//   openscad -D 'kolo_d=18' -D 'hridel_d=2.20' -o excentr_18mm_hridel_2.20.stl excentr.scad

dil = "excentr";        // "excentr" nebo "zkouska" (destička s otvory na vyzkoušení lisování)

hridel_d   = 2.2;       // otvor pro hřídel (změřeno 1,97 mm); PETG: 2,2 sedí podle zkušební destičky (14. 12. 2026); v PLA bylo 2,15
naboj_d    = 6;         // vnější průměr náboje
naboj_h    = 6;         // délka náboje včetně kolečka (kolik se nasune na hřídel)
kolo_d     = 18;        // průměr kolečka: 18 (menší) nebo 22 (větší, víc třese, potřebuje vyšší podložku)
kolo_t     = 3;         // tloušťka kolečka
sroub_r    = kolo_d / 2 - 3;  // vzdálenost otvorů pro šroubky od osy = jak moc „excentrický“ (6 nebo 8 mm)
// otvory pro samořezné šroubky do PLA/PETG, malé otvory tiskárna tiskne asi o 0,2 mm menší
sroub_d    = [2.1,      // M2 (1,9 bylo moc těsné)
              2.3,      // M2,5
              2.7,      // M3
              3.2,      // vrut 3,5
              3.6];     // M4
srazeni    = 0.4;       // zkosení spodních hran otvorů proti rozplácnuté první vrstvě (elephant's foot)

zkouska_d  = [2.0, 2.1, 2.2, 2.3, 2.4, 2.5];  // zkouška pro PETG (14. 12. 2026); v PLA byly 1,7–2,1 všechny těsné (7. 12. 2026)

$fn = 64;

// otvor průchozí výškou h, dole rozšířený zkosením
module otvor(d, h) {
    translate([0, 0, -1]) cylinder(d = d, h = h + 2);
    translate([0, 0, -0.01]) cylinder(d1 = d + 2 * srazeni, d2 = d, h = srazeni);
}

module excentr() {
    difference() {
        union() {
            cylinder(d = kolo_d, h = kolo_t);
            cylinder(d = naboj_d, h = naboj_h);
        }
        otvor(hridel_d, naboj_h);
        for (i = [0 : len(sroub_d) - 1])
            rotate(i * 360 / len(sroub_d)) translate([sroub_r, 0, 0]) otvor(sroub_d[i], kolo_t);
    }
}

module zkouska() {
    krok = 9;
    difference() {
        union() {
            translate([-krok / 2, -6, 0]) cube([krok * len(zkouska_d), 12, 2]);
            for (i = [0 : len(zkouska_d) - 1])
                translate([i * krok, 2, 0]) cylinder(d = naboj_d, h = naboj_h);
        }
        for (i = [0 : len(zkouska_d) - 1]) {
            translate([i * krok, 2, 0]) otvor(zkouska_d[i], naboj_h);
            translate([i * krok, -4, 1.4])
                linear_extrude(1) text(zkouska_d[i] == floor(zkouska_d[i]) ? str(zkouska_d[i], ".0") : str(zkouska_d[i]), size = 2.2, halign = "center", valign = "center");
        }
    }
}

if (dil == "zkouska") zkouska(); else excentr();
