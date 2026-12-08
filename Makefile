# Veřejný web bastleni.oram.cz: zdroje ve verejny-web/, výstup v site/ (není v gitu).

SERVER = flaim@oram.cz:/www/bastleni/

.PHONY: web nahled nasadit fotka video

# Sestaví site/ z Markdownu a šablony
web:
	python3 -B verejny-web/build.py

# Sestaví web i s rozpracovanými lekcemi (zverejnit: datum v budoucnu) a pustí ho na http://localhost:8765
nahled:
	python3 -B verejny-web/build.py --koncepty
	python3 -m http.server 8766 --bind 127.0.0.1 --directory site

# Sestaví web bez rozpracovaných lekcí a nahraje ho na server
nasadit: web
	rsync -az --delete site/ $(SERVER)

# Připraví fotku pro web: zmenší na 1600 px, odstraní metadata (GPS, datum, telefon), případně otočí.
#   make fotka Z=~/Downloads/IMG_1234.jpg JAKO=auto-novy [OTOCIT=90]
# Pak doplňte popisek do verejny-web/fotky.txt. Na fotce nesmí být obličej dítěte.
fotka:
	@test -n "$(Z)" -a -n "$(JAKO)" || { echo "Použití: make fotka Z=soubor.jpg JAKO=nazev [OTOCIT=90]"; exit 1; }
	@tmp=$$(mktemp -d) && \
	sips -s format png $(if $(OTOCIT),-r $(OTOCIT)) -Z 1600 "$(Z)" --out "$$tmp/f.png" >/dev/null && \
	sips -s format jpeg -s formatOptions 82 "$$tmp/f.png" --out "verejny-web/static/foto/$(JAKO).jpg" >/dev/null && \
	rm -r "$$tmp" && echo "verejny-web/static/foto/$(JAKO).jpg"

# Připraví krátké video do galerie místo GIFu: bez zvuku a metadat, H.264, delší strana 960 px, náhled .jpg.
#   make video Z=~/Downloads/VID_1234.mp4 JAKO=vibrobot-jizda [OD=3] [DELKA=8]
# Pak doplňte popisek jmeno.mp4 do verejny-web/fotky.txt. Ve videu nesmí být obličej dítěte ani slyšet hlasy (zvuk se zahodí).
video:
	@test -n "$(Z)" -a -n "$(JAKO)" || { echo "Použití: make video Z=soubor.mp4 JAKO=nazev [OD=0] [DELKA=10]"; exit 1; }
	@ffmpeg -v error -y -ss $(or $(OD),0) -t $(or $(DELKA),10) -i "$(Z)" -an -map_metadata -1 \
		-vf "scale='if(gt(iw,ih),960,-2)':'if(gt(iw,ih),-2,960)',fps=30" -c:v libx264 -crf 28 -preset slow -pix_fmt yuv420p \
		-movflags +faststart "verejny-web/static/foto/$(JAKO).mp4"
	@ffmpeg -v error -y -i "verejny-web/static/foto/$(JAKO).mp4" -frames:v 1 -q:v 4 "verejny-web/static/foto/$(JAKO).jpg"
	@ls -lh "verejny-web/static/foto/$(JAKO).mp4" | awk '{print $$5, $$9}'
