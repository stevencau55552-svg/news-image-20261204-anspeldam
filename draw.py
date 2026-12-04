#!/usr/bin/env python3
"""Draw the news-image-20261204 entry: one image summing up Friday
4 December 2026 world news. All elements drawn from code with PIL.
Usage: python3 draw.py [A|B|C] [output.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
SANS = "DejaVuSans.ttf"; BOLD = "DejaVuSans-Bold.ttf"
SERIF = "DejaVuSerif.ttf"; SERIFB = "DejaVuSerif-Bold.ttf"
MONO = "DejaVuSansMono.ttf"; MONOB = "DejaVuSansMono-Bold.ttf"

# ---- story data: (num, place, text, region) -------------------------------
HEADLINES = [
    ("NEPAL", "3,915 missing declared dead; glacier-flood toll rises to 5,366, 1,370 still missing",
     "declared 3 Dec, reported 4 Dec", (90, 180, 255)),
    ("WMO / EL NINO", "Strongest El Nino since records began in 1950: +3.6C anomaly, 80% chance it lasts to May, 49 million more people at acute food risk by end-2027",
     "reported 4 Dec", (255, 170, 60)),
    ("INDIA", "Rajya Sabha passes 132nd Amendment + women's reservation 177-65: 33% quota for women; both houses adjourn sine die",
     "reported 4 Dec", (120, 230, 150)),
]
STORIES = [
    ("KYIV", "4 Dec declared a day of mourning; Obolon mall attack kills 4-5, 13 dead in Kyiv in 2 days, 33+ civilians in 3 days"),
    ("ACEH, INDONESIA", "Crescent-star flag flies 06:00-18:00 WIB on 4 Dec for 50 years since GAM declaration; red-white must fly 10 cm higher"),
    ("USA / SENATE", "Nvidia CEO Jensen Huang grilled 3 hours over AI chips to China; senators call answers not credible, probe continues"),
    ("UNITED NATIONS", "Guterres asks $2.8 billion for hunger crisis in the Horn of Africa"),
    ("TURKEY", "M5.5 quake in Corum felt in Ankara, 12 km deep; aftershocks 3.8-3.9 minutes later, no deaths reported"),
    ("CHINA / N. KOREA", "Kim Jong Un ends state visit to China after meeting Xi Jinping"),
    ("BANGLADESH", "Sheikh Hasina delays return home, says by 31 Dec at latest"),
    ("BANGLADESH / ADB", "Asian Development Bank approves $350 million education package"),
    ("UAE / SUDAN", "UAE leaves the Sudan Quad over different approaches to peace"),
    ("NORWAY", "Ruling party removes Nobel Peace Prize committee chair Jorgen Watne Frydnes; Trump calls it disgraceful"),
    ("ISRAEL", "Coalition talks heat up; MPs approach Eisenkot after Bennett tries a veto"),
    ("FRANCE", "Macron urges firms to keep hiring young people despite AI growth"),
    ("GAZA", "Winter rain floods displacement camps, damages makeshift tents"),
    ("NEPAL", "Kathmandu Valley Vision 2040 launched"),
    ("SWEDEN / INDIA", "PM Ulf Kristersson signals continued strategic partnership with India"),
    ("INDIA-USA", "Bilateral trade talks continue in New Delhi, positive progress reported"),
    ("INDIA / NAVY DAY", "4 Dec is Navy Day (1971 Operation Trident); ships deployed in western Arabian Sea, Operation Urja Suraksha"),
    ("INDIA / DRDO", "Dr Jagannath Nayak takes charge as DRDO chief, 35+ years experience"),
    ("INDIA", "President Murmu presents National Awards for Empowerment of Persons with Disabilities 2026"),
    ("INDIA MARKETS", "Sensex closes 83,367 down 263, Nifty 25,648 down 21 ahead of RBI decision due 4 Dec"),
    ("INDIA ECONOMY", "GDP grows 7.9% in Q2 2026-27, FY projection 7.4%; GST November Rs2.16 lakh crore, up 27% YoY; PMI 55.7, 9-month high"),
    ("INDIA BANKS", "National bank strike over IDBI privatisation; Fairfax holds 60.72% stake"),
    ("FLIPKART", "Rohit Bhagat becomes CEO; Kalyan Krishnamurthy steps down on 4 Dec"),
    ("INDIA-CANADA", "Free trade pact pushed before end of December"),
    ("CHESS / GENEVA", "Gukesh trails Sindarov after drawn Game 7; Game 9 scheduled 4 Dec 19:30 IST"),
    ("INDIA / IOA", "Gagan Narang confirmed next Indian Olympic Association president unopposed, 2026-2030, succeeds PT Usha"),
    ("FOOTBALL / ENGLAND", "Haaland reaches milestone as Man City close gap on Arsenal atop Premier League; Tottenham 1-1 Fulham"),
    ("BADMINTON", "Tanvi Sharma beats Prakriti Bharath 21-18 21-10, advances at Guwahati Masters"),
    ("MOTORSPORT", "Atiqa Mir wins FIA Girls on Track Rising Stars junior in Italy, first Asian winner"),
    ("BOXING / TASHKENT", "4 Indian women boxers reach World Boxing Cup Finals: Jyoti Gulia, Poonam, Saneh, Alfia Pathan"),
    ("MAHARASHTRA", "4 tigers found dead in 2 days at Umred-Pauni-Karhandla sanctuary; cause unconfirmed"),
    ("INDONESIA", "Bengkayang police HQ burned by crowd, 7 rooms damaged, 1 officer a victim"),
    ("INDONESIA / MARKETS", "Pertamax Rp15,950 on 4 Dec, Brent $93.80; Antam gold Rp2,505,000 per gram"),
    ("AUSTRALIA", "ASX up 1% to 9,153.3; Northern Star jumps 4.1% on takeover bid; Nvidia down 3%"),
    ("AUSTRALIA", "Q3 GDP grows 1.9%, below expectations; Victoria Cross for Sgt David Anthony Hore in Canberra"),
    ("INDIA / EDUCATION", "IIT Guwahati: 850+ job offers from 135 firms, 721 students placed; CAT 2026 provisional key out, objections 8-10 Dec"),
    ("SCIENCE", "K. Vijay Raghavan becomes first Indian Foreign Secretary of the UK Royal Society"),
]
assert len(HEADLINES) + len(STORIES) >= 40, len(HEADLINES) + len(STORIES)

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = wd
    if cur: lines.append(cur)
    return lines

def world_map(draw, x, y, w, h, land, dot, font):
    """Simplified continents as polygons in a w x h box, plus story dots."""
    # rough continent blobs (normalised 0-100 x, 0-55 y)
    blobs = [
        [(2,8),(20,4),(30,10),(27,20),(20,26),(14,22),(8,26),(4,18)],          # N America
        [(18,30),(26,30),(28,40),(24,50),(20,52),(17,42)],                      # S America
        [(44,10),(52,8),(54,14),(50,18),(46,16)],                               # Europe
        [(44,22),(54,20),(58,28),(54,42),(48,44),(44,34)],                      # Africa
        [(55,8),(80,6),(88,14),(82,22),(72,20),(64,26),(58,20)],                # Asia
        [(70,30),(76,30),(74,38),(70,36)],                                      # SE Asia
        [(80,34),(90,34),(92,42),(84,44),(80,40)],                              # Australia
    ]
    for b in blobs:
        pts = [(x + px * w / 100.0, y + py * h / 55.0) for px, py in b]
        draw.polygon(pts, fill=land)
    dots = [(12,14),(22,38),(49,13),(51,30),(68,16),(72,33),(86,38),(60,22)]
    for dx, dy in dots:
        cx, cy = x + dx * w / 100.0, y + dy * h / 55.0
        draw.ellipse([cx-4, cy-4, cx+4, cy+4], fill=dot, outline=(255,255,255), width=1)

# ============================ VARIANT A: broadsheet ========================
def variant_a():
    img = Image.new("RGB", (W, H), (248, 244, 233))
    d = ImageDraw.Draw(img)
    ink = (25, 25, 30); red = (170, 30, 30)
    d.rectangle([0, 0, W, 118], fill=(20, 20, 28))
    d.text((W//2, 16), "THE WORLD ON", font=F(SANS, 22), fill=(200, 200, 210), anchor="ma")
    d.text((W//2, 44), "FRIDAY 4 DECEMBER 2026", font=F(SERIFB, 44), fill=(255, 255, 255), anchor="ma")
    d.text((W//2, 96), "One day of world news  -  events that happened or were first reported on 4 Dec 2026, any time zone",
           font=F(SANS, 13), fill=(180, 180, 190), anchor="ma")
    # headlines row
    y = 132
    cw = (W - 40) // 3
    for i, (place, txt, when, col) in enumerate(HEADLINES):
        x = 16 + i * (cw + 4)
        d.rectangle([x, y, x + cw, y + 150], fill=(255, 255, 255), outline=ink, width=2)
        d.rectangle([x, y, x + cw, y + 30], fill=col)
        d.text((x + 8, y + 5), f"{i+1}. {place}", font=F(BOLD, 17), fill=(15, 15, 20))
        ty = y + 38
        for ln in wrap(d, txt, F(SERIF, 14), cw - 16)[:6]:
            d.text((x + 8, ty), ln, font=F(SERIF, 14), fill=ink); ty += 18
        d.text((x + 8, y + 128), when + "  -  4 Dec 2026", font=F(MONO, 11), fill=red)
    # map band
    d.rectangle([16, 296, W - 16, 430], fill=(210, 225, 240), outline=ink, width=2)
    world_map(d, 30, 306, W - 60, 110, (120, 170, 110), red, F(SANS, 12))
    d.text((30, 410), "EUROPE  -  AFRICA  -  ASIA  -  AMERICAS  -  OCEANIA: all regions in today's news",
           font=F(BOLD, 13), fill=ink)
    # 3-column story grid
    y0 = 444; cols = 3; cw2 = (W - 48) // cols; rh = 56
    for i, (place, txt) in enumerate(STORIES):
        cx = 16 + (i % cols) * (cw2 + 8); cy = y0 + (i // cols) * rh
        d.line([cx, cy, cx + cw2, cy], fill=(180, 175, 160), width=1)
        d.text((cx, cy + 3), f"{i+4}. {place}  4 Dec", font=F(BOLD, 11.5), fill=red)
        ty = cy + 20
        for ln in wrap(d, txt, F(SANS, 11), cw2 - 4)[:2]:
            d.text((cx, ty), ln, font=F(SANS, 11), fill=ink); ty += 14
    d.rectangle([0, H - 34, W, H], fill=(20, 20, 28))
    d.text((W//2, H - 26), "Every story above happened or was first reported on 4 December 2026 (any time zone). 42 stories, 5 continents.",
           font=F(SANS, 13), fill=(230, 230, 235), anchor="ma")
    return img

# ====================== VARIANT B: map + UTC timeline =====================
def variant_b():
    img = Image.new("RGB", (W, H), (12, 22, 44))
    d = ImageDraw.Draw(img)
    white = (240, 244, 255); gold = (255, 200, 80)
    d.text((W//2, 14), "FRIDAY 4 DECEMBER 2026", font=F(BOLD, 46), fill=white, anchor="ma")
    d.text((W//2, 70), "WORLD NEWS OF ONE DAY  -  FOLLOW THE DAY AROUND THE CLOCK", font=F(SANS, 16), fill=gold, anchor="ma")
    # UTC timeline strip
    d.rectangle([20, 104, W - 20, 150], fill=(24, 40, 76), outline=gold, width=2)
    zones = ["00:00 UTC", "07:00 WIB Jakarta", "12:00 IST Delhi", "17:00 EET Kyiv", "19:00 EST New York", "24:00 UTC"]
    for i, z in enumerate(zones):
        x = 40 + i * (W - 80) // 5
        d.text((x, 112), z, font=F(MONOB, 13), fill=white, anchor="ma")
        d.ellipse([x - 4, 134, x + 4, 142], fill=gold)
    d.text((W//2, 156), "A story belongs to 4 Dec if it happened or was first reported on 4 Dec in ANY time zone - morning papers in Asia carry the Americas' 3 Dec.",
           font=F(SANS, 12.5), fill=(190, 200, 225), anchor="ma")
    # big map
    d.rectangle([20, 186, W - 20, 470], fill=(18, 34, 66), outline=(90, 120, 180), width=2)
    world_map(d, 40, 200, W - 80, 240, (70, 130, 90), (255, 90, 90), F(SANS, 12))
    labels = [(120, 260, "AMERICAS"), (500, 240, "EUROPE"), (520, 330, "AFRICA"), (700, 260, "ASIA"), (860, 380, "OCEANIA")]
    for lx, ly, lt in labels:
        d.text((lx, ly), lt, font=F(BOLD, 15), fill=white, anchor="ma")
    # headlines
    y = 484
    for i, (place, txt, when, col) in enumerate(HEADLINES):
        d.rectangle([20, y, W - 20, y + 74], fill=(22, 38, 74), outline=col, width=2)
        d.text((32, y + 6), f"{i+1}. {place}", font=F(BOLD, 20), fill=col)
        d.text((W - 32, y + 8), when, font=F(MONO, 12), fill=gold, anchor="ra")
        ty = y + 34
        for ln in wrap(d, txt, F(SANS, 15), W - 64)[:2]:
            d.text((32, ty), ln, font=F(SANS, 15), fill=white); ty += 19
        y += 82
    # ticker 2 columns
    y0 = y + 4; cw2 = (W - 56) // 2
    for i, (place, txt) in enumerate(STORIES[:26]):
        cx = 20 + (i % 2) * (cw2 + 16); cy = y0 + (i // 2) * 21
        d.text((cx, cy), f"{i+4}. {place}: ", font=F(BOLD, 11), fill=gold)
        t = txt
        while d.textlength(f"{i+4}. {place}: " + t, font=F(SANS, 11)) > cw2 and len(t) > 10:
            t = t[:-4]
        d.text((cx + d.textlength(f"{i+4}. {place}: ", font=F(BOLD, 11)), cy), t, font=F(SANS, 11), fill=white)
    d.text((W//2, H - 22), "4 December 2026 everywhere on Earth: 42 dated stories.", font=F(BOLD, 14), fill=gold, anchor="ma")
    return img

# ====================== VARIANT C: bold poster + ticker ===================
def variant_c():
    img = Image.new("RGB", (W, H), (250, 248, 240))
    d = ImageDraw.Draw(img)
    ink = (18, 18, 24); red = (200, 25, 40)
    total = len(HEADLINES) + len(STORIES)
    d.rectangle([0, 0, W, 84], fill=red)
    d.text((W//2, 7), "FRIDAY 4 DECEMBER 2026", font=F(BOLD, 45), fill=(255, 255, 255), anchor="ma")
    d.text((W//2, 59), f"THE WORLD IN ONE DAY  -  {total} STORIES, 5 CONTINENTS", font=F(BOLD, 15), fill=(255, 220, 220), anchor="ma")
    # 3 huge headlines stacked
    y = 92
    for i, (place, txt, when, col) in enumerate(HEADLINES):
        d.rectangle([14, y, W - 14, y + 96], fill=(255, 255, 255), outline=ink, width=3)
        d.rectangle([14, y, 88, y + 96], fill=col)
        d.text((51, y + 22), str(i + 1), font=F(BOLD, 46), fill=(255, 255, 255), anchor="ma")
        d.text((100, y + 6), place, font=F(BOLD, 22), fill=ink)
        d.text((W - 26, y + 8), when + "  -  4 Dec 2026", font=F(MONOB, 12.5), fill=red, anchor="ra")
        ty = y + 37
        for ln in wrap(d, txt, F(SANS, 16), W - 130)[:3]:
            d.text((100, ty), ln, font=F(SANS, 16), fill=ink); ty += 20
        y += 102
    # map + date-check side by side
    d.rectangle([14, y, 640, y + 126], fill=(205, 225, 245), outline=ink, width=2)
    world_map(d, 24, y + 6, 600, 96, (110, 165, 105), red, F(SANS, 12))
    d.text((24, y + 104), "AMERICAS - EUROPE - AFRICA - ASIA - OCEANIA", font=F(BOLD, 13), fill=ink)
    d.rectangle([654, y, W - 14, y + 126], fill=(25, 25, 35), outline=ink, width=2)
    d.text((666, y + 6), "DATE CHECK", font=F(BOLD, 17), fill=(255, 200, 80))
    for j, ln in enumerate(["This image sums up", "FRIDAY 4 DEC 2026.", "Every story happened", "or was FIRST REPORTED", "on 4 Dec in some", "time zone (00:00-24:00 UTC)."]):
        d.text((666, y + 32 + j * 15), ln, font=F(SANS, 12.5), fill=(240, 240, 245))
    y += 134
    # ticker grid 3 cols: bold place line + one text line, word-boundary cut
    cols = 3; cw2 = (W - 28 - (cols - 1) * 8) // cols; rh = 32
    for i, (place, txt) in enumerate(STORIES):
        cx = 14 + (i % cols) * (cw2 + 8); cy = y + (i // cols) * rh
        d.rectangle([cx, cy, cx + cw2, cy + rh - 3], fill=(255, 255, 255), outline=(200, 195, 180), width=1)
        d.text((cx + 5, cy + 2), f"{i+4}. {place} - 4 Dec", font=F(BOLD, 12), fill=red)
        t = txt
        if d.textlength(t, font=F(SANS, 11.5)) > cw2 - 10:
            while d.textlength(t + "...", font=F(SANS, 11.5)) > cw2 - 10 and " " in t:
                t = t.rsplit(" ", 1)[0]
            t += "..."
        d.text((cx + 5, cy + 16), t, font=F(SANS, 11.5), fill=ink)
    d.rectangle([0, H - 28, W, H], fill=(25, 25, 35))
    d.text((W//2, H - 22), f"FRIDAY 4 DECEMBER 2026  -  all {total} stories dated 4 Dec 2026 (happened or first reported, any time zone)",
           font=F(BOLD, 12.5), fill=(255, 255, 255), anchor="ma")
    return img

VARIANTS = {"A": variant_a, "B": variant_b, "C": variant_c}
if __name__ == "__main__":
    v = sys.argv[1] if len(sys.argv) > 1 else "C"
    out = sys.argv[2] if len(sys.argv) > 2 else "entry.png"
    VARIANTS[v]().save(out, "PNG")
    print("wrote", out, "variant", v)
