"""gen_back.py - writes the two back pages that are worked out from the other chapters: 90-usual-suspects.md and 91-by-product.md. Run after build.py, then build again."""
import json, re, os
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(B)
rows = {r["id"]: r for r in json.load(open(f"{R}/rows.json"))}
key = {}
for f in sorted(os.listdir(f"{B}/content/frag")):
    if f.endswith("-sources.tsv"):
        for l in open(f"{B}/content/frag/{f}"):
            p = l.rstrip("\n").split("\t"); key.setdefault(p[2], p[0])
DO = {'update': 'Freeze updates a week before. Already done: open the link and find yours', 'cable': 'Swap it for one that works', 'fw': 'Allow the app through it', 'onelib': 'Play it from another deck in the booth, over link', 'power': 'Push the lead home. Look at the strip', 'trim': 'Set it so peaks sit near 0 dB'}
link = lambda i: f"/{rows[i]['chapter']}/#{i}"
# id, what it is, rows that name it. The first four are pinned by the owner.
S = [("mic", "Mic left on, buzzing under the music", "mi-left-on hb-mic-on"),
     ("cue", "Headphone cue button not on", "hp-cue-off"),
     ("rmx", "Effects unit in, and the send/return button on the mixer not pressed", "mx-rmx mx-source"),
     ("eth", "Ethernet cable not in a deck", "ln-cable")]
O = [("cable", "Bad cable. Audio, USB, network or DMX", "co-plug-wiggle co-cable mi-cable ln-cable1 lc-cable bs-hdmi nw-crack"),
     ("input", "Input switch on the wrong source", "channel-input mx-input ns-new-dj ns-usb-mixer lc-djm-input"),
     ("hub", "Something plugged into a USB hub", "co-hub lc-hub us-hub lc-djm-hub"),
     ("output", "Software playing out of the wrong output", "ns-laptop-itself ns-hdmi ns-rekordbox lc-rb-audio lc-vdj-asio"),
     ("wifi", "Wi-Fi and a cable both on in one laptop", "ln-wifi ln-laptop nw-two sy-pio-wifi"),
     ("xf", "Crossfader on the wrong side", "crossfader-side mx-xfadercut ho-xf"),
     ("master", "Master level or attenuator down", "master-down master-att mx-quiet"),
     ("eq", "EQ or filter left turned", "eq-killed ho-eq"),
     ("power", "Power lead loose, or a strip switched off", "power-loose ns-everything pa-nolight po-loose"),
     ("trim", "Trim too low or too high", "channel-trim hp-trim ho-gain"),
     ("fw", "Windows firewall", "ln-firewall ln-fw nd-firewall"),
     ("perm", "Mac asking permission for a device, a folder or the network", "lc-allow lc-locked3 nu-perm-doc nu-mic ds-ss-mac"),
     ("charger", "Laptop charger buzz", "hb-charger hb-usb"),
     ("buffer", "Buffer too small", "co-crackle"),
     ("batt", "Laptop saving power", "co-power-plan co-win-power co-phone"),
     ("onelib", "Stick made for a different age of deck", "us-exfat us-onelib us-old-nolib us-ntfs"),
     ("amps", "Too much level into the amps", "pa-clip-always pa-thermal pa-limit-idle"),
     ("fxleft", "An effect left on", "mx-beatfx ho-fx mi-fx"),
     ("mirror", "Screen on mirror when it should be extended, or the other way round", "bs-mirror pw-mirror pw-res"),
     ("addr", "Two lights on one address, or the wrong universe", "ln-addr ln-node-uni ln-mode"),
     ("mbatt", "Wireless mic battery", "mi-wl-batt mi-wl-batt-lies"),
     ("heat", "Heat. Laptop, amp or speaker", "cr-hot pa-thermal-mute pa-clip-steady co-hot"),
     ("update", "An update the week of the show", "nu-cdj364 nu-routing nu-driver lc-midi11"),
     ("mastercue", "Cue/master knob at one end", "hp-mix-master hp-mix-cue"),
     ("split", "One side dead, or split cue on", "ns-one-side hp-split hp-one-ear")]
def build(e):
    i, what, ids = e
    ids = [x for x in ids.split() if x in rows]
    ks = []
    for x in ids:
        for s in rows[x]["sources"]:
            k = key[s["url"]]
            if k not in ks: ks.append(k)
    return i, what, ids, ks
top = [build(e) for e in S]
rest = sorted((build(e) for e in O), key=lambda e: -len(e[3]))[:21]
rest = [e for e in rest if e[2]]
out = ["## The usual suspects", "", "The first four are the ones the person who runs this page meets most. The rest are in order of how many of the pages used here name the fault. That is a count of sources, not of nights. Nobody publishes how often a crossfader is on the wrong side.", "", "[[TABLE:suspects|25 things to check first]]", "", "| id | Fault | What to do | Pages that name it | Source |", "|---|---|---|---|---|"]
for i, w, ids, ks in top + rest:
    a = rows[ids[0]]
    more = ", ".join(f"[{'also' if n == 0 else 'and'} {n + 2}]({link(x)})" for n, x in enumerate(ids[1:4]))
    out.append(f"| us-top-{i} | [{w}]({link(ids[0])}) | {DO.get(i, a['first_try'])} | {len(ks)} | {' '.join(ks[:6])} |")
open(f"{B}/content/parts/90-usual-suspects.md", "w").write("\n".join(out) + "\n")
# ---- by product: a row belongs to a product when its text or its source title names it
NEW = [("DJM-V10", r"DJM-V10"), ("DJM-S7, S9, S11 and S5", r"DJM-S\d"), ("DJM-450", r"DJM-450"), ("euphonia", r"(?i)euphonia"), ("MODEL 1", r"MODEL 1\b"), ("CDJ-850 and CDJ-900", r"CDJ-(850|900)"), ("XDJ-700", r"XDJ-700"), ("XDJ-XZ", r"XDJ-XZ"), ("XDJ-RR", r"XDJ-RR"), ("Ecler", r"Ecler"), ("Audio-Technica", r"Audio-Technica|AT-LP|System 10"), ("Stanton", r"Stanton"), ("Ortofon", r"Ortofon"), ("Phase", r"\bPhase\b.*(remote|receiver|MWM)|MWM"),
 ("Roland and Boss boxes", r"SP-404|TR-8S|TR-6S|MC-\d|\bRC-\d"), ("Akai MPC and Force", r"\bMPC|Akai Force"), ("Elektron", r"Elektron|Digitakt|Digitone|Octatrack|Syntakt|Analog Rytm"), ("Maschine", r"Maschine"), ("Novation", r"Novation|Launchpad|Launchkey|Circuit Tracks"), ("Ableton Push and Move", r"\bPush [123]\b|Ableton Move"), ("Korg", r"Korg|volca|Electribe"), ("Teenage Engineering", r"Teenage Engineering|OP-Z|OP-1|EP-133|Pocket Operator"), ("Arturia", r"Arturia|MiniFreak|KeyStep|BeatStep"), ("Moog", r"Moog"), ("Nord", r"\bNord\b"), ("Eurorack", r"Eurorack|Doepfer"), ("TORAIZ", r"TORAIZ"),
 ("dBTechnologies", r"dBTechnologies"), ("Turbosound", r"Turbosound"), ("Mackie", r"Mackie"), ("Alto", r"\bAlto\b"), ("HK Audio", r"HK Audio"), ("LD Systems", r"LD Systems"), ("FBT", r"\bFBT\b"), ("Bose", r"\bBose\b"), ("d&b", r"d&b"), ("L-Acoustics", r"L-Acoustics"), ("Meyer Sound", r"Meyer"), ("Nexo", r"Nexo"), ("Powersoft", r"Powersoft"), ("Linea Research", r"Linea Research"), ("Lab.gruppen", r"Lab\.? ?gruppen"),
 ("dbx ZonePRO", r"ZonePRO"), ("Q-SYS", r"Q-SYS"), ("Biamp", r"Biamp"), ("Symetrix", r"Symetrix"), ("Crestron", r"Crestron"), ("Cloud zone mixers", r"\bCloud (CX|Z|DCM|CDI|zone)"), ("Sonos", r"Sonos"), ("Rode", r"\bR(ode|ØDE)\b"), ("DJI Mic", r"DJI Mic"), ("Mipro", r"(?i)mipro"), ("Line 6 wireless", r"Line 6"), ("Logitech and Kensington clickers", r"Logitech|Kensington|R400|R500"), ("Zoom", r"\bZoom\b(?! H)"), ("Microsoft Teams", r"\bTeams\b"), ("Google Meet", r"\bMeet\b"),
 ("grandMA2", r"grandMA2"), ("ChamSys QuickQ", r"QuickQ"), ("Zero 88", r"Zero 88"), ("LightShark", r"(?i)lightshark"), ("Nicolaudie", r"Nicolaudie|STICK-"), ("Pangolin", r"Pangolin|QuickShow|BEYOND"), ("LaserOS", r"LaserOS"), ("MDG", r"\bMDG\b"), ("Look Solutions", r"Look Solutions"), ("Antari", r"Antari"), ("Smoke Factory", r"Smoke Factory"), ("Hazebase", r"Hazebase"),
 ("Panasonic projectors", r"Panasonic"), ("Barco", r"Barco"), ("Christie", r"Christie"), ("NEC", r"\bNEC\b"), ("BenQ", r"BenQ"), ("Optoma", r"Optoma"), ("ViewSonic", r"ViewSonic"), ("Canon projectors", r"Canon"), ("Sony projectors and TVs", r"Sony"), ("Samsung TVs and signs", r"Samsung (TV|sign|QM|QB)"), ("LG TVs and signs", r"\bLG\b"), ("Brompton", r"Brompton"), ("NovaStar", r"(?i)novastar"), ("Huidu", r"Huidu"), ("RGBlink", r"(?i)rgblink"), ("Magnimage", r"(?i)magnimage"),
 ("KaraFun", r"KaraFun"), ("AirDrop and Quick Share", r"AirDrop|Quick Share"), ("iPad", r"iPad")]
PR = [("CDJ-3000", r"CDJ-3000(?!X)"), ("CDJ-3000X", r"CDJ-3000X"), ("CDJ-2000 and CDJ-2000NXS2", r"CDJ-2000|NXS"), ("XDJ-1000MK2", r"XDJ-1000"), ("XDJ-RX3 and XDJ-RX", r"XDJ-RX"), ("XDJ-AZ", r"XDJ-AZ"), ("XDJ-AN", r"XDJ-AN"), ("OPUS-QUAD", r"OPUS"), ("OMNIS-DUO", r"OMNIS"), ("DJM-A9", r"DJM-A9"), ("DJM-V5", r"DJM-V5"), ("DJM-750MK2", r"DJM-750"), ("DJM-900NXS2", r"DJM-900"), ("DJM-250MK2", r"DJM-250"), ("Allen & Heath Xone mixers", r"Xone"), ("Denon DJ and Engine DJ", r"Denon|SC5000|SC6000|LC6000|Engine DJ|Engine Lighting"), ("rekordbox", r"rekordbox"), ("Serato", r"Serato"), ("Traktor", r"Traktor"), ("VirtualDJ", r"VirtualDJ"), ("djay", r"\bdjay"), ("DJUCED and Hercules", r"DJUCED|Hercules"), ("Technics and other turntables", r"turntable|PLX|Technics"), ("Mac", r"\bMac\b|macOS"), ("Windows laptops", r"Windows"), ("Shure wireless", r"Shure|SLX|QLX|BLX|GLX|PSM\d"), ("QSC speakers and amps", r"QSC|K\.2"), ("JBL speakers", r"JBL|EON|PartyBox"), ("Yamaha speakers and amps", r"DXR|DXS|DZR|Yamaha (PX|XMS|PC)"), ("Crown amps", r"Crown"), ("grandMA3", r"grandMA3"), ("ChamSys MagicQ", r"MagicQ|ChamSys"), ("Avolites Titan", r"Avolites|Titan"), ("ETC Hog", r"\bHog\b"), ("MADRIX", r"MADRIX"), ("ENTTEC nodes", r"ENTTEC"), ("SoundSwitch", r"SoundSwitch"), ("Resolume", r"Resolume"), ("OBS", r"\bOBS\b"), ("NDI", r"\bNDI\b"), ("Dante", r"Dante"), ("Epson projectors", r"Epson"), ("Blackmagic", r"Blackmagic|DeckLink|UltraStudio"), ("Behringer X32 and Midas M32", r"X32|M32"), ("Behringer Wing", r"\bW(ing|ING)\b.*Behringer|Behringer.*\bW(ing|ING)\b"), ("Allen & Heath digital desks", r"\bSQ\b|\bQu\b|\bCQ\b"), ("Yamaha digital desks", r"Yamaha (TF|DM3|QL|CL)|\b(TF|DM3|QL)\b"), ("Soundcraft", r"Soundcraft"), ("PreSonus", r"PreSonus|StudioLive"), ("Mixing Station", r"Mixing Station"), ("Ableton Live", r"Ableton"), ("QLab", r"QLab"), ("MainStage", r"MainStage"),
 ("DDJ controllers", r"DDJ-"), ("Rane", r"\bRane\b"), ("Numark", r"Numark"), ("Reloop", r"Reloop"), ("RMX-1000 and RMX-IGNITE", r"RMX"), ("Mixxx", r"Mixxx"), ("Chauvet", r"Chauvet"), ("ADJ", r"\bADJ\b"), ("Martin moving lights", r"Martin|MAC \d"), ("Robe", r"\bRobe\b|Robin"), ("Elation", r"Elation"), ("Clay Paky", r"Clay Paky|Claypaky|Sharpy"), ("Wireless DMX", r"CRMX|W-DMX|D-Fi|WiFLY|[Ww]ireless DMX"),
 ("QLC+", r"QLC"), ("Lightkey", r"Lightkey"), ("Obsidian Onyx", r"(?i)onyx"), ("ETC Eos and ColorSource", r"\bEos\b|ColorSource"), ("Daslight", r"Daslight"), ("MadMapper", r"MadMapper"), ("VDMX", r"VDMX"), ("TouchDesigner", r"TouchDesigner"), ("vMix", r"vMix"), ("PowerPoint and Keynote", r"PowerPoint|Keynote"), ("Millumin", r"Millumin"), ("ProPresenter", r"ProPresenter"), ("Colorlight and Linsn", r"Colorlight|Linsn"),
 ("CO2 effects", r"CO2|CO₂"), ("Confetti", r"[Cc]onfetti"), ("Cold sparks", r"[Cc]old spark|Sparkular"), ("iPhone", r"iPhone"), ("Android phones", r"Android"), ("Safety Curtain", r"Safety Curtain"), ("Sennheiser", r"Sennheiser"), ("RCF", r"\bRCF\b"), ("Electro-Voice", r"Electro-Voice"), ("UPS, any make", r"\bUPS\b"), ("Generators and power stations", r"[Gg]enerator|EcoFlow|power station"), ("Martin and High End Systems haze", r"HQ-100|FQ-100|High End"), ("Lasers, any make", r"\blaser")] + NEW
HW = {"Behringer X32 and Midas M32", "Behringer Wing", "Allen & Heath digital desks", "Yamaha digital desks", "Soundcraft", "PreSonus", "Mixing Station", "QLab", "DDJ controllers", "Rane", "Numark", "Reloop", "RMX-1000 and RMX-IGNITE", "Mixxx", "Chauvet", "ADJ", "Martin moving lights", "Robe", "Elation", "Clay Paky", "QLC+", "Lightkey", "Obsidian Onyx", "ETC Eos and ColorSource", "Daslight", "MadMapper", "VDMX", "TouchDesigner", "vMix", "Millumin", "ProPresenter", "Colorlight and Linsn", "Sennheiser", "RCF", "Electro-Voice", "CDJ-3000", "CDJ-3000X", "CDJ-2000 and CDJ-2000NXS2", "XDJ-1000MK2", "XDJ-RX3 and XDJ-RX", "XDJ-AZ", "XDJ-AN", "OPUS-QUAD", "OMNIS-DUO", "DJM-A9", "DJM-V5", "DJM-750MK2", "DJM-900NXS2", "DJM-250MK2", "Allen & Heath Xone mixers"} | {n for n, _ in NEW}
out = ["## By product", "", "Find the name on the box. Each link goes to the row.", ""]
n = 0; names = []
for name, rx in sorted(PR, key=lambda x: x[0].lower()):
    hits = []
    for r in rows.values():
        if "symptom" not in r or r["chapter"] in ("usual-suspects",): continue
        t = " ".join(str(r.get(k, "")) for k in ("symptom", "likely_cause", "first_try", "next_try"))
        if name in HW: t += " " + " ".join(x["title"] for x in r["sources"] if len(r["sources"]) <= 2)
        if re.search(rx, t, 0 if name != "Lasers, any make" else re.I): hits.append(r)
    if not hits: continue
    n += 1; names.append(name)
    out += [f"### {name}", ""] + [f"- [{r['symptom'].replace('[', '(').replace(']', ')')}]({link(r['id'])})" for r in hits] + [""]
anchor = lambda x: re.sub(r"[^a-z0-9]+", "-", x.replace("&", "&amp;").lower()).strip("-")[:70]
out[4:4] = [" · ".join(f"[{x}](#{anchor(x)})" for x in names), ""]
open(f"{B}/content/parts/91-by-product.md", "w").write("\n".join(out))
# ---- every message or code a box can show, by the text on it
MSG = r"message|light|code|says|error"; TT = {t["id"]: t["title"] for t in json.load(open(f"{R}/tables.json")) if t["columns"][0] != "Symptom" and re.search(MSG, t["title"], re.I) and not re.search(r"battery|batteries|house light|how long", t["title"], re.I) and t["kind"] != "tree"}
CODE = re.compile(r'"[^"]{2,}"|\b[A-Z]{1,2}-?\d{1,4}\b|\b(?:ERR|ERROR|PROT|CLIP|FAULT)\b')
groups = {}
for r in rows.values():
    if r["chapter"] in ("usual-suspects", "by-product", "glossary", "by-country", "gear-by-model") or "ask" in r: continue
    v = [str(x) for k, x in r.items() if k not in ("table", "chapter", "id", "url", "sources", "why", "other_causes", "more_to_try", "when_to_stop", "see")]
    more = ""
    if r["table"] in TT: name = " - ".join(v[:2]); more = v[2] if len(v) > 2 else ""
    elif "symptom" in r and re.search(r'"[^"]{2,}"', r["symptom"]): name = r["symptom"]
    else: continue
    groups.setdefault(r["chapter"], []).append((name.replace("[", "(").replace("]", ")"), r["id"], (more or r.get("first_try", "")).replace("[", "(").replace("]", ")")))
out = ["## Codes and messages", "", "What the screen says or the light does. Type the words into the box to cut the list down.", ""]
CT = {c["slug"]: c for c in json.load(open(f"{B}/content/chapters.json"))["chapters"]}
for c in sorted(groups, key=lambda c: CT.get(c, {}).get("n", 99)):
    t = open(next(f"{B}/content/parts/{f}" for f in os.listdir(f"{B}/content/parts") if f[3:-3] == c)).readline()[3:].strip()
    out += [f"### {t}", ""] + [f"- [{n}]({link(i)})" + (f" {m}" if len(m) > 1 else "") for n, i, m in sorted(groups[c], key=lambda x: x[0].strip('"').lower())] + [""]
open(f"{B}/content/parts/94-by-message.md", "w").write("\n".join(out))
print(sum(map(len, groups.values())), "codes and messages")
print(len(top + rest), "suspects,", n, "products")
