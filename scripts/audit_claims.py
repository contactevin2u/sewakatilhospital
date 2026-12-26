#!/usr/bin/env python3
"""Claim audit for renthospitalbed.my against the canonical claim registry
(katil-hospital-bed.my data/official-facts.json, claimRules).

Counts, per rule, the published claims that break the registry: mustNotPublish
items, delivery times other than the owner's (same day in the Klang Valley, 1 day elsewhere in
the Peninsula, 3 days to Sabah and Sarawak), an order cut-off time, permanent stock, hedge wording, business markup that does not match the company, non-canonical prices, unverified counts and unverified instalment terms, the
government-emblem and AI 'Free Installation' images, full rent-to-own credit, and promises of a five-minute reply or a 24-hour line.

    python scripts/audit_claims.py            # summary
    python scripts/audit_claims.py -v         # every hit with its sentence
    python scripts/audit_claims.py --strict   # exit 1 if anything is found

Published text = visible text + meta/alt/title attributes + JSON-LD. Other
<script>, <style> and HTML comments are ignored.
"""
from __future__ import annotations
import collections, html, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8")
I = re.I

MUST_NOT = {
    "RM715 Ultra rental": r"RM\s?715",
    "2-year warranty": r"(?:\b2|dua|two)[- ]?(?:tahun|years?)\s*(?:waranti|warranty|jaminan|guarantee)|(?:waranti|warranty|jaminan)\s*(?:2|dua)\s*tahun|2\s*年保修|两年保修|2\s*ஆண்டு\s*உத்தரவாத",
    "98% on time": r"98\s*%",
    "lowest-price claim": r"termurah|harga paling murah|lowest[- ]price|cheapest|price match|最便宜|最低价|மிகக் குறைந்த விலை",
    "10,000+ families/beds": r"10[,.]?000\s*\+?\s*(?:keluarga|families|beds|katil|pelanggan|customers)",
    "mattress included": r"(?:sewa|harga|rental|price)(?:(?!tidak)[^.|]){0,40}(?<!tidak )termasuk[^.|]{0,40}tilam(?![^.|]{0,40}jika disenaraikan)|tilam,? rel sisi,? IV pole[^.|]{0,30}(?:dalam pakej|lengkap)|including (?:a )?(?:medical-grade )?mattress|mattress included|include[^.|]{0,40}mattress(?![^.|]{0,60}only when)|包括床垫|包含床垫|免费床垫",
    "MDA/KKM certified": r"lulus\s+KKM|KKM\s*(?:&|dan|and)?\s*MDA[- ]licensed|berdaftar KKM|approved by KKM|KKM approval|certified by|diluluskan oleh|approved by\b|KKM认证|通过KKM|MDA\s*认证|认证产品|certified products?|KKM[^.|]{0,40}அங்கீகரிக்கப்பட்ட|(?<!\": \")certification\b|pensijilan KKM",
    "Superbrands winner": r"superbrand",
    "universal free delivery": r"penghantaran percuma|free delivery|免费送货|இலவச டெலிவரி|Lembah Klang Percuma|hantar(?:an)? percuma",
    "universal free setup": r"pemasangan percuma|pemasangan\s*(?:<[^>]+>\s*)?PERCUMA|pasang percuma|setup percuma|free (?:professional )?(?:setup|installation)|免费安装|இலவச நிறுவல்|PERCUMA\s*:\s*Setup|pemasangan dan latihan percuma|FREE:\s*Setup|免费：\s*安装|இலவசம்:\s*செட்அப்",
    "Malay placeholder in zh/ta": r"(?:分期|தவணை)\s*[:：]\s*sebut harga bertulis",
}
# Delivery times for hospital beds (owner, 22 Dec 2026; LORRY_DAYS in yaya-med src/data/facts.ts), stated flat:
# the same day in the Klang Valley, 1 day elsewhere in the Peninsula, 3 days to Sabah and Sarawak. Any other number
# of hours or days is flagged, and so is "esok". For the islands (ferry) the day is arranged on WhatsApp.
HOURS = (r"\bbeberapa\s+jam\b|\b\d+(?:\s*[-–]\s*\d+)?\s*jam\b|\b\d+(?:\s*[-–]\s*\d+)?[- ]hours?\b|"
         r"\d+(?:\s*[-–]\s*\d+)?\s*(?:个)?小时|\d+(?:\s*[-–]\s*\d+)?\s*மணி\s*நேர")
DAYS = r"\b\d+(?:\s*[-–]\s*\d+)?\s*hari\b(?!\s*seminggu)|\b\d+(?:\s*[-–]\s*\d+)?\s*(?:working )?days?\b|\besok\b"
DELIVERY_CTX = r"hantar|penghantaran|sampai|delivery|deliver|送|到|டெலிவரி|setup|pasang|install|安装|நிறுவ"
EXEMPT_CTX = (r"hotline|kecemasan|emergency|sokongan|support|热线|紧急|அவசர|ஹாட்லைன்|24/7|operasi|beroperasi|"
              r"respons|response|hubungi balik|check today|查询今天|சரிபாருங்கள்|online|jam sehari|hours a day|tersedia 24|posisi|position|bedsore|"
              r"kudis|褥疮|தொழில்நுட்ப|technician|servis|service|维修|pengesahan bertulis|minit|minute|分钟")
# The delivery zone of a location page. Kuala Selangor and Sabak Bernam pay the RM280 fee, so they are outside the Klang Valley.
KLANG_VALLEY_PAGE = (r"^katil-hospital-(?:ampang|bangi|bangsar|banting|batu|bukit-bintang|cheras|cyberjaya|damansara|gombak|"
                     r"kajang|kepong|klang|kuala-lumpur|mont-kiara|petaling-jaya|puchong|putrajaya|rawang|segambut|selangor|"
                     r"selayang|sentul|sepang|serdang|setapak|shah-alam|sri-petaling|subang-jaya|titiwangsa|wangsa-maju)\.html$")
EAST_PAGE = (r"^katil-hospital-(?:sabah|sarawak|beaufort|bintulu|kapit|keningau|kota-belud|kota-kinabalu|kuching|kudat|kunak|"
             r"lahad-datu|miri|papar|ranau|sandakan|semporna|sibu|sri-aman|tambunan|tawau|tuaran)\.html$")
# On a page for the whole country (and on the Selangor page) every day count and every same-day promise names its area.
AREA_DAYS = (r"\b1 hari (?:ke|di) (?:Semenanjung lain|Kuala Selangor dan Sabak Bernam)|\b3 hari (?:ke|di) Sabah dan Sarawak|"
             r"\b1 day elsewhere in Peninsular Malaysia|\b3 days to Sabah and Sarawak|"
             # table rows: the area is the row heading, the day count stands under it
             r"\bSemenanjung lain 1 hari|\b(?:Kota Kinabalu dan Kuching|Sabah dan Sarawak) 3 hari|"
             r"\bElsewhere in Peninsular Malaysia 1 day|\b(?:Kota Kinabalu and Kuching|Sabah and Sarawak) 3 days")
SAME_DAY = r"(?:hari|petang|malam) yang sama|hari sama|(?<!order )hari ini|same[- ]day|当天|அதே நாள"
KLANG_VALLEY = r"Lembah Klang|Klang Valley|巴生谷|கிளாங்"
# The area cards on the contact page carry the area in the card's heading.
CONTACT_CARDS = {"Penghantaran: hari yang sama", "Penghantaran: 1 hari", "Penghantaran: 3 hari"}
# Customer testimonials report one past delivery; they are not an offer.
TESTIMONIALS = ("abang yang pasang", "Delivered the same day, and the installer", "4个小时就送到",
                "当天就送到了", "அதே நாள் டெலிவரி, நிறுவிய அண்ணன்", "4 மணி நேரத்தில் Shah Alam வீட்டிற்கு", "Katil sampai dalam 3 jam je")
# The fastest publishable time is 3 hours (selected Klang Valley orders, in writing).
SUB3 = (r"\b[12](?:\s*[-–]\s*\d+)?\s*jam\b|\b\d+(?:\s*[-–]\s*\d+)?\s*minit\b|kurang dari sejam|"
        r"\bwithin [12] hours?|\b[12]-hour|(?<!\d)[12]\s*小时|(?<!\d)[12]\s*மணி")
SUB3_EXEMPT = (r"setup|pasang|pemasangan|install|bacaan|respons|response|dari gudang kami,|jam dari gudang|perjalanan|"
               r"tukar|posisi|position|tersedia|hubungi balik|hubungi anda|hotline|kecemasan|proses \d+ minit")
# Market prices quoted for other sellers' second-hand beds or repairs are not our price.
PRICE_EXEMPT = r"second hand|sekali bayar|nampak murah|tanggung sendiri|TTPM"

# The owner has given no order cut-off time (registry, orderCutOffRule), so none is published.
CUTOFF = (r"(?:sebelum|before)\s*(?:jam|pukul)?\s*\d{1,2}(?:[:.]\d{2})?\s*(?:pm|p\.m\.|petang|tengah hari|noon)\b|"
          r"(?:下午|中午)\s*\d{0,2}\s*(?:点|时)?\s*(?:前|之前)")
# There is no source for permanent stock, or for stock near each town.
STOCK = r"stok\s*(?:sentiasa|sedia)?\s*ada\b|stock\s*sentiasa\s*ada|always in stock|ready stock\s*berdekatan"
# The bed arrives assembled (owner, 15 Dec 2026), so no page says it comes in parts or folded, is put
# together in the room, or takes a number of minutes to set up.
ASSEMBLY = (r"secara bahagian|keadaan dilipat|(?<!di)pasang (?:terus )?di (?:unit|bilik|dalam)\b|(?<!siap )dipasang di dalam|"
            r"(?:setup|pemasangan|keseluruhan proses|pasang katil)[^.|]{0,60}\d+\s*(?:[-–]\s*\d+\s*)?minit")
# Beds go to the islands by ferry, so an island page promises neither the same day nor a slot today.
ISLAND_PAGE = (r"^katil-hospital-(?:labuan(?:-town)?|victoria|rancha-rancha|layang-layangan|pohon-batu|kiamsam|"
               r"bebuloh|patau-patau|langkawi)\.html$")
ISLAND = r"hari yang sama|hari ini|same[- ]day"

def allowed_days(rel: str) -> str:
    """The day counts a page may state."""
    if re.search(EAST_PAGE, rel):
        return r"\b3 hari\b"
    if re.search(LOCATION_PAGE, rel) and not re.search(KLANG_VALLEY_PAGE, rel) and not re.search(ISLAND_PAGE, rel):
        return r"\b1 hari\b"
    return AREA_DAYS

def is_same_day_outside_klang_valley(seg: str, rel: str) -> bool:
    if re.search(KLANG_VALLEY_PAGE, rel) or not (re.search(SAME_DAY, seg, I) and re.search(DELIVERY_CTX, seg, I)):
        return False
    return not any(t in seg for t in TESTIMONIALS) and (bool(re.search(LOCATION_PAGE, rel)) or not re.search(KLANG_VALLEY, seg))

def is_counted_delivery(seg: str, rel: str) -> bool:
    seg = re.sub(allowed_days(rel), " ", seg, flags=I)
    counted = re.search(HOURS, seg, I) or re.search(DAYS, seg, I)
    return bool(counted and re.search(DELIVERY_CTX, seg, I)
                and not re.search(EXEMPT_CTX, seg, I) and not any(t in seg for t in TESTIMONIALS)
                and not re.search(r"memaklumkan|notify|jam dari gudang", seg, I))

# Owner rule, 27 Dec 2026: state what is true flat out or leave it out. Legal pages keep their own terms.
HEDGES = (r"disahkan (?:secara )?bertulis|pengesahan bertulis|sebut harga bertulis|terma sewa bertulis|tertakluk (?:kepada|pada)|"
          r"terma (?:&|dan) syarat (?:dikenakan|terpakai)|kes demi kes|bukan nasihat perubatan|bukan pengganti nasihat|"
          r"confirmed in writing|written quotation|per written|subject to|terms (?:&|and) conditions apply|case by case|"
          r"not medical advice|not a substitute for|书面(?:确认|报价)|视情况而定|எழுத்துப்பூர்வ|\*\s*(?:Harga|Price|Terma)")
LEGAL = r"^(?:privacy-policy|terms-conditions)\.html$"
COUNTS = r"\b\d{2,3}[,.]?\d{0,3}\s*\+\s*(?:keluarga|families|family|pelanggan|customers|ulasan|reviews|Malaysian families)|\d+\+\s*(?:家庭|马来西亚家庭|评论)|\d[\d,]*\+\s*(?:குடும்ப|மதிப்புரை|திருப்தியான)|10\+\s*(?:Tahun|Years|年|ஆண்டு)|\b\d{2}%\s*(?:pelanggan|of customers|客户|வாடிக்கையாளர)"
INSTAL = r"0\s*%\s*(?:faedah|interest|instal|分期|利息|தவணை|வட்டி)|ansuran\s*0\s*%|0\s*%\s*(?:sehingga|up to)|tanpa faedah|interest[- ]free|RM\s?(?:33|158|159|249|259)\b"

# Checked against raw HTML: these live in src attributes, which published_text() drops.
RAW_RULES = {
    # Jata Negara + MDA logo reads as government endorsement; state the registration as text instead.
    "government emblem image": r"KKM (?:&|&amp;|%26) ?MDA Icon|KKM%20%26%20MDA",
    # AI-generated picture (Gemini watermark) whose filename advertised free installation.
    "AI 'Free Installation' image": r"Free(?: |%20)Installation\.(?:webp|png)",
    # The company is a Store (it sells and rents equipment); it treats nobody.
    "MedicalBusiness markup": r'"@type"\s*:\s*"MedicalBusiness"',
    # The prices have no end date.
    "priceValidUntil": r"priceValidUntil",
}
# A location page is a service area, not a branch: no business record or coordinates of its own.
LOCATION_PAGE = r"^katil-hospital-[a-z-]+\.html$"
LOCATION_RAW_RULES = {
    "LocalBusiness on a location page": (r'"@type"\s*:\s*"LocalBusiness"', ()),
    "coordinates on a location page": (r"GeoCoordinates", ("katil-hospital-kota-kinabalu.html", "katil-hospital-sabah.html", "katil-hospital-kuching.html")),
}
# Rent-to-own is partial and case by case (owner, 2026-09-19): the text must say "part of" and invite a talk.
RENT_CREDIT = (r"tolak[^.|]{0,40}bayaran sewa|rent you have paid|"
               r"(?:bayaran sewa|rental payments?|rent paid|租金|வாடகை கொடுப்பனவ)[^.|]{0,60}"
               r"(?:ditolak|deducted|go(?:es)? toward|credited|扣除|抵扣|கழிக்க)|rent[- ]to[- ]own (?:plan|program|option)")
# "Rent first, buy later" (Sewa Dulu / 先租后买) is not a credit promise and stays allowed.
RENT_CREDIT_PARTIAL = r"sebahagian|part of|部分|ஒரு பகுதி"
RENT_CREDIT_TALK = r"bincang|ask us about"

# The phone line and WhatsApp are open every day from 8:00am to 10:00pm (owner, 27 Dec 2026). Nothing supports a
# reply time or a line that is answered all night.
PROMISE = (r"(?:respons|balas|jawab|reply|response|respond|回复|பதில்)[^.|]{0,30}\b\d+\s*(?:minit|minutes?|jam|hours?)\b|"
           r"hubungi balik dalam|\d+\s*分钟内回复|நிமிடத்தில் பதில்|24/7|24\s*jam sehari|24 hours a day|"
           r"(?:hotline|热线|ஹாட்லைன்)[^.|]{0,40}(?:24|bila-bila masa)|sentiasa standby")

RENT = [150, 250, 450]
BUY = [799, 1349, 2799, 5500]
ALLOWED = set(RENT + BUY + [199, 399, 280, 380, 50000])
for r in RENT:
    for n in range(1, 25):
        ALLOWED.add(r * n)
        for b in BUY:
            ALLOWED.add(abs(b - r * n))
for n in (1, 3, 6, 9, 12):
    ALLOWED.add(100 * n)  # 3F minus 2F monthly difference x months (comparison tables)
# The English comparison quotes what other companies publish (checked 27 December 2026).
RIVAL_PRICES = {"blog/best-hospital-bed-rental-malaysia/index.html": {90, 100, 190, 275, 290, 300, 400, 500, 600, 700, 1000}}
# The first payment is one month of rent plus one-way delivery.
ALLOWED |= {r + d for r in RENT for d in (250, 280, 380)}
RIVAL_DELIVERY = "Selected areas, within 24 hours"
MONTHLY = r"RM\s?(\d[\d,]*)(?:\s*[-–]\s*(?:RM\s?)?(\d[\d,]*))?\s*(?:/\s*|\s+)(?:bulan|sebulan|month|mo|月|மாதம்)"

def published_text(raw: str) -> str:
    raw = re.sub(r"<!--.*?-->", " ", raw, flags=re.S)
    raw = re.sub(r"<style.*?</style>", " ", raw, flags=re.S | I)
    raw = re.sub(r"<script(?![^>]*ld\+json).*?</script>", " ", raw, flags=re.S | I)
    attrs = re.findall(r'\b(?:content|alt|title|aria-label)="([^"]*)"', raw)
    raw = re.sub(r"<(?:br|/p|/h\d|/li|/td|/th|/div|/summary|/title|/button|/label)[^>]*>", " | ", raw, flags=I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    text = html.unescape(raw + " | " + " | ".join(attrs))
    return re.sub(r"\s+", " ", text)

def segments(text: str):
    for s in re.split(r"(?<=[.!?。！？])\s+|\s\|\s|\n|\"\s*,\s*\"|[{}]", text):
        s = s.strip(" |\"")
        if s:
            yield s

def audit(verbose=False):
    files = sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts and "TEMPLATE" not in p.name)
    hits = collections.defaultdict(list)
    for f in files:
        raw = f.read_text(encoding="utf-8", errors="ignore")
        text = published_text(raw)
        rel = f.relative_to(ROOT).as_posix()
        for name, rx in RAW_RULES.items():
            for m in re.finditer(rx, raw, I):
                hits[name].append((rel, raw[max(0, m.start()-60):m.end()+20]))
        if re.search(LOCATION_PAGE, rel):
            for name, (rx, allowed) in LOCATION_RAW_RULES.items():
                for m in re.finditer(rx, raw, I):
                    if rel not in allowed:
                        hits[name].append((rel, raw[max(0, m.start()-60):m.end()+20]))
        for name, rx in MUST_NOT.items():
            for m in re.finditer(rx, text, I):
                hits["mustNotPublish: " + name].append((rel, text[max(0, m.start()-60):m.end()+60]))
        for seg in segments(text):
            card = rel == "contact.html" and seg in CONTACT_CARDS
            if is_counted_delivery(seg, rel) and not seg.rstrip().endswith("?") and seg != RIVAL_DELIVERY \
               and not card and not re.search(LEGAL, rel):
                hits["delivery time other than the owner's"].append((rel, seg[:220]))
            if is_same_day_outside_klang_valley(seg, rel) and not card and not re.search(LEGAL, rel):
                hits["same-day promise outside the Klang Valley"].append((rel, seg[:220]))
            if re.search(CUTOFF, seg, I) and not re.search(LEGAL, rel):
                hits["order cut-off time"].append((rel, seg[:220]))
            if re.search(STOCK, seg, I):
                hits["permanent stock claim"].append((rel, seg[:220]))
            if re.search(HEDGES, seg, I) and not re.search(LEGAL, rel):
                hits["hedge wording"].append((rel, seg[:220]))
            if re.search(SUB3, seg, I) and re.search(DELIVERY_CTX, seg, I) and not re.search(SUB3_EXEMPT, seg, I) \
               and not any(t in seg for t in TESTIMONIALS):
                hits["sub-3-hour delivery promise"].append((rel, seg[:220]))
            if re.search(PROMISE, seg, I) and not any(t in seg for t in TESTIMONIALS):
                hits["reply-time or 24-hour promise"].append((rel, seg[:220]))
            if re.search(ASSEMBLY, seg, I):
                hits["bed assembled in the room"].append((rel, seg[:220]))
            if re.search(ISLAND_PAGE, rel) and re.search(ISLAND, seg, I):
                hits["same-day promise on an island page"].append((rel, seg[:220]))
            if re.search(RENT_CREDIT, seg, I) and not (re.search(RENT_CREDIT_PARTIAL, seg, I)
                                                       and re.search(RENT_CREDIT_TALK, seg, I)):
                hits["unqualified rent-to-own credit"].append((rel, seg[:220]))
        for m in re.finditer(COUNTS, text, I):
            hits["unverified count"].append((rel, text[max(0, m.start()-50):m.end()+50]))
        for m in re.finditer(INSTAL, text, I):
            hits["unverified instalment term"].append((rel, text[max(0, m.start()-50):m.end()+50]))
        for m in re.finditer(MONTHLY, text, I):
            if re.search(r"perbezaan|difference|beza", text[max(0, m.start()-25):m.start()], I):
                continue  # a price difference, not a monthly rent
            vals = [int(g.replace(",", "")) for g in m.groups() if g]
            if any(v not in RENT for v in vals):
                hits["non-canonical monthly rent"].append((rel, text[max(0, m.start()-60):m.end()+40]))
        for m in re.finditer(r"RM\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\s*[-–]\s*RM?\s?(\d{1,3}(?:,\d{3})+|\d+))?", text):
            if re.search(PRICE_EXEMPT, text[max(0, m.start()-80):m.end()+40], I):
                continue
            for g in m.groups():
                if g and int(g.replace(",", "")) not in ALLOWED | RIVAL_PRICES.get(rel, set()):
                    hits["non-canonical price"].append((rel, text[max(0, m.start()-60):m.end()+40]))
                    break
    return files, hits

if __name__ == "__main__":
    verbose = "-v" in sys.argv
    files, hits = audit(verbose)
    print(f"{len(files)} HTML files audited")
    total = 0
    for rule in sorted(hits):
        n = len(hits[rule]); total += n
        fs = len({h[0] for h in hits[rule]})
        print(f"  {n:6}  {rule}  ({fs} files)")
        if verbose:
            seen = collections.Counter(re.sub(r"\s+", " ", h[1]) for h in hits[rule])
            for s, c in seen.most_common(40):
                print(f"          {c:4}x  {s}")
    print(f"  {total:6}  TOTAL")
    if "--strict" in sys.argv and total:
        sys.exit(1)
