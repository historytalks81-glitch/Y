"""
story.py - "What if India and Pakistan had never split?"  (what-if explainer, NO route line)
Times come from a word-level forced alignment of assets/voiceover.mp3 (silences already removed).
"""
AUDIO_FILE = "voiceover.mp3"
VIDEO_END = 64.05
UNROLL_CUT = -180.0
HOOK_EASE = True
HOOK_BLUR = 2.0
AVATAR_CAP = (170, 40, 40)
CAPTION = dict(size=42, y=1060)

PHRASES = [
    ('What if India and Pakistan had never split?', 0.06, 2.49, {'pakistan', 'india', 'split'}),
    ('Imagine waking up in one country', 2.49, 4.30, {'country'}),
    ('of 1.7 billion people.', 4.30, 6.37, {'billion', '1.7'}),
    ('First, there would be one central bank.', 6.37, 8.35, {'bank'}),
    ('One rupee in every pocket,', 8.35, 9.72, {'rupee'}),
    ('from Karachi to Kolkata.', 9.72, 11.00, {'karachi', 'kolkata'}),
    ('No exchange rates,', 11.00, 11.87, {'rates'}),
    ('and no border money changers.', 11.87, 13.39, {'changers'}),
    ('Amritsar and Lahore', 13.39, 14.48, {'amritsar', 'lahore'}),
    ('are only about 50 kilometers apart.', 14.48, 16.36, {'apart', '50'}),
    ('Instead of a closed border,', 16.36, 17.53, {'closed'}),
    ('they would be one busy trade corridor.', 17.80, 19.71, {'trade', 'corridor'}),
    ('Trains would run straight', 19.71, 20.86, {'trains'}),
    ('from Karachi to Delhi to Mumbai.', 20.86, 22.71, {'karachi', 'mumbai', 'delhi'}),
    ('One railway network,', 22.71, 23.63, {'railway'}),
    ('one ticket.', 23.63, 24.20, {'ticket'}),
    ('Karachi and Mumbai would be sister ports', 24.20, 26.16, {'karachi', 'ports', 'mumbai'}),
    ('of the same economy,', 26.16, 27.09, {'economy'}),
    ('shipping goods across the Arabian Sea.', 27.09, 28.93, {'arabian'}),
    ('And cricket?', 28.93, 29.45, {'cricket'}),
    ('One national team.', 29.45, 30.46, {'team'}),
    ('Imagine one batting lineup', 30.46, 31.89, {'batting'}),
    ('with stars from Lahore, Delhi and Mumbai.', 31.89, 34.22, {'mumbai', 'delhi', 'lahore'}),
    ('The biggest rivalry would be between', 34.22, 35.76, {'rivalry'}),
    ('your own city teams.', 35.76, 36.92, {'city'}),
    ('Bollywood and the film studios of Lahore', 36.92, 38.88, {'bollywood', 'lahore'}),
    ('would become one giant industry,', 38.88, 40.83, {'giant'}),
    ('with one audience of hundreds of millions.', 40.83, 42.91, {'hundreds', 'millions'}),
    ('The Indus rivers would be managed', 42.91, 44.29, {'indus'}),
    ('by one government,', 44.29, 45.17, {'government'}),
    ('from the Himalayas to the Arabian Sea.', 45.17, 46.93, {'arabian', 'himalayas'}),
    ("You'd carry one passport.", 46.93, 48.14, {'passport'}),
    ('Visit Lahore for the weekend,', 48.14, 49.23, {'lahore'}),
    ('no visa needed.', 49.23, 50.02, {'visa'}),
    ('And one flag would fly over every border post,', 50.02, 52.67, {'flag'}),
    ('though nobody can say what it would look like.', 52.67, 54.52, {'nobody'}),
    ("Of course, it's just a fantasy.", 54.52, 56.26, {'fantasy'}),
    ('Real life took a different road.', 56.26, 57.58, {'road'}),
    ('But imagining it shows', 57.58, 58.70, {'imagining'}),
    ('how close these neighbors are on the map.', 58.70, 60.52, {'close', 'map'}),
    ('1.7 billion people.', 60.52, 62.35, {'billion', '1.7'}),
    ('1 currency.', 62.35, 63.08, {'currency'}),
    ('1 what-if.', 63.08, 64.05, {'what-if'})
]

# no travelling line in this video: two dummy waypoints, the schedule keeps the tip at 0 -> nothing is drawn
WAYPOINTS = [("A", 67.0, 24.9, "w"), ("B", 74.6, 31.6, "w")]
ROUTE_SCHEDULE = [(0.0, "A"), (99.0, "A")]
ROUTE_HIDE = []
WALKER = None

KAR = (67.01, 24.86); KOL = (88.36, 22.57); DEL = (77.21, 28.61); MUM = (72.88, 19.08)
LAH = (74.36, 31.55); AMR = (74.87, 31.63); WAG = (74.6, 31.58)
BLUE = (40, 150, 240); RED = (210, 36, 46); GREEN = (30, 170, 80); ROYAL = (50, 90, 190); TEAL = (30, 110, 200)

CAMERA = [
    (0.0, 74.4, 31.5, 72.0, -38, 58),          # hook: extreme close-up above the Lahore-Amritsar border
    (1.9, 78.0, 24.5, 14.0, 0, 36),            # landing: all of South Asia
    (3.2, 78.5, 25.0, 15.0, 8, 40),
    (5.0, 79.0, 25.5, 17.0, -8, 42),           # 1.7 billion people
    (6.4, 77.4, 27.6, 26.0, 6, 44),            # central bank, Delhi
    (8.3, 69.0, 25.5, 34.0, -12, 46),          # rupee, Karachi
    (10.0, 70.0, 25.0, 30.0, -6, 46),
    (10.9, 87.0, 23.0, 34.0, 10, 46),          # whip -> Kolkata
    (12.0, 86.0, 23.5, 32.0, 14, 46),
    (13.4, 74.6, 31.6, 95.0, -10, 48),         # whip -> Amritsar / Lahore
    (16.2, 74.6, 31.6, 92.0, -4, 46),
    (17.8, 74.6, 31.6, 72.0, 6, 48),
    (19.7, 74.0, 31.6, 60.0, 10, 48),
    (20.9, 72.6, 24.4, 34.0, 8, 44),           # whip -> Karachi / Delhi / Mumbai
    (22.7, 72.6, 24.2, 32.0, -6, 46),
    (24.2, 70.2, 22.2, 40.0, -14, 48),         # sister ports
    (27.0, 69.5, 21.5, 34.0, -8, 46),
    (28.9, 72.0, 24.5, 22.0, 10, 42),          # cricket
    (31.9, 75.0, 25.5, 24.0, -8, 44),
    (34.2, 75.0, 25.5, 26.0, 8, 44),
    (36.9, 73.0, 19.6, 46.0, -10, 46),         # Bollywood, Mumbai
    (38.3, 74.4, 31.0, 42.0, 8, 46),           # -> Lahore studios
    (40.0, 74.5, 27.0, 17.0, -6, 42),
    (42.9, 73.6, 30.0, 23.0, -16, 48),         # Indus
    (45.1, 76.0, 33.0, 34.0, -10, 48),         # Himalayas
    (46.9, 68.4, 24.8, 36.0, 12, 48),          # -> Arabian Sea / delta
    (48.1, 74.4, 31.5, 46.0, 6, 46),           # weekend in Lahore
    (50.0, 74.4, 31.5, 52.0, -6, 46),
    (50.4, 71.6, 27.7, 26.0, -14, 44),         # border posts
    (53.0, 71.6, 27.7, 24.0, 6, 40),
    (54.6, 76.0, 25.0, 9.0, 0, 34),            # "just a fantasy": pull out
    (57.0, 76.0, 25.0, 12.0, 8, 38),
    (58.7, 74.6, 31.6, 30.0, -8, 46),          # how close on the map
    (60.4, 74.6, 31.6, 90.0, 0, 46),
    (64.5, 74.6, 31.6, 90.0, 0, 46),
]

EVENTS = [
    # ---- HOOK (0 - 2.5)
    dict(type="badge", geo=(74.4, 31.5), t0=0.12, t1=3.0, fade=1.2, r=52, world=14, exp=1.15, rmin=20, rmax=270, shape="hex", spin=-34),
    dict(type="country", names=["India"], color=(255, 150, 40), alpha=0.50, t0="w0:never", t1="w1:one", fade=0.3),
    dict(type="country", names=["Pakistan"], color=(30, 170, 80), alpha=0.55, t0="w0:never", t1="w1:one", fade=0.3),
    dict(type="tag", text="WHAT IF?", screen=(360, 250), t0=1.55, t1="p0e", size=104, rot=-5, mode="red"),
    # ---- 1  one country
    dict(type="country", names=["India", "Pakistan"], color=(40, 150, 240), alpha=0.50, t0="w1:one", t1="p5e", fade=0.6, **{"in": 0.6}),
    dict(type="tag", text="ONE COUNTRY", screen=(360, 250), t0="w1:one", t1="p2", size=96, rot=4, mode="blue"),
    # ---- 2  1.7 billion
    dict(type="counter", fmt="{n} MILLION", final_fmt="1.7 BILLION", n0=0, n1=1700, screen=(360, 250), c0="w2:1.7", c1="w2:people", t0="p2", t1="p2e", size=88, mode="white", final_mode="yellow", rot=-3),
    dict(type="tag", text="PEOPLE", screen=(360, 340), t0="w2:people", t1="p3", size=64, rot=3, mode="white"),
    # ---- 3  one central bank
    dict(type="pin", geo=DEL, t0="p3", t1="p3e"),
    dict(type="icon", kind="house", geo=DEL, dy=-120, t0="w3:central", t1="p3e", r=62, fill=ROYAL, world=26, rmin=40, rmax=84),
    dict(type="tag", text="ONE CENTRAL BANK", screen=(360, 250), t0="w3:one", t1="p3e", size=50, rot=-4, mode="blue"),
    # ---- 4/5  one rupee, Karachi -> Kolkata
    dict(type="tag", text="ONE RUPEE", geo=KAR, dy=-190, t0="w4:one", t1="p5", size=84, rot=-6, mode="yellow"),
    dict(type="icon", kind="loop", geo=KAR, dy=-90, t0="w4:rupee", t1="p5", r=58, fill=BLUE, world=34, rmin=36, rmax=80),
    dict(type="pin", geo=KAR, t0="w5:karachi", t1="w5:kolkata"),
    dict(type="tag", text="KARACHI", geo=KAR, dy=-90, t0="w5:karachi", t1="w5:kolkata", size=56, rot=-4, mode="white"),
    dict(type="pin", geo=KOL, t0="w5:kolkata", t1="p7"),
    dict(type="tag", text="KOLKATA", geo=KOL, dy=-110, t0="w5:kolkata", t1="p7", size=60, rot=4, mode="white"),
    # ---- 6/7  no exchange rates, no money changers
    dict(type="icon", kind="loop", geo=KOL, dx=-120, dy=-250, t0="p6", t1="p7e", r=62, fill=BLUE, fill_to=RED, t_change="w6:rates", slash_t0="w6:rates+0.25", world=32, rmin=40, rmax=84),
    dict(type="tag", text="NO EXCHANGE RATES", screen=(360, 250), t0="w6:exchange", t1="p7", size=44, rot=-5, mode="red"),
    dict(type="tag", text="NO MONEY CHANGERS", screen=(360, 250), t0="w7:money", t1="p7e", size=44, rot=5, mode="red"),
    # ---- 8/9  Amritsar & Lahore, 50 km
    dict(type="pin", geo=LAH, t0="w8:amritsar", t1="p12"),
    dict(type="pin", geo=AMR, t0="w8:amritsar", t1="p12"),
    dict(type="tag", text="AMRITSAR", geo=AMR, dx=150, dy=-150, t0="w8:amritsar", t1="p10", size=58, rot=5, mode="white"),
    dict(type="tag", text="LAHORE", geo=LAH, dx=-150, dy=-150, t0="w8:lahore", t1="p10", size=58, rot=-5, mode="white"),
    dict(type="arrow", a=dict(geo=LAH), b=dict(geo=AMR), gap=8, lift=-4, t0="w9:are", t1="p10", grow=0.7, color=(255, 255, 255), width=5, dash=(10, 12), head=False),
    dict(type="tag", text="50 KM", screen=(360, 300), t0="w9:50", t1="p10", size=110, rot=-4, mode="red"),
    # ---- 10  closed border -> 11 trade corridor
    dict(type="icon", kind="jail", screen=(360, 490), t0="w10:closed", t1="p11+0.9", r=70, fill=(190, 30, 44), slash_t0="p11"),
    dict(type="tag", text="CLOSED BORDER", screen=(360, 360), t0="w10:closed", t1="p11", size=62, rot=-4, mode="red"),
    dict(type="poly", coords=[(74.14, 31.44), (74.60, 31.52), (75.02, 31.58), (75.02, 31.74), (74.60, 31.66), (74.14, 31.60)], color=(40, 200, 90), line=(210, 255, 210), alpha=0.75, t0="p11", t1="p12", fade=0.5),
    dict(type="icon", kind="car", screen=(360, 490), t0="w11:one+0.2", t1="p12", r=70, fill=GREEN),
    dict(type="tag", text="ONE TRADE CORRIDOR", screen=(360, 360), t0="w11:busy", t1="p12", size=42, rot=4, mode="blue"),
    # ---- 12/13  trains Karachi - Delhi - Mumbai
    dict(type="pin", geo=KAR, t0="p12", t1="p14"),
    dict(type="pin", geo=DEL, t0="p12", t1="p14"),
    dict(type="pin", geo=MUM, t0="p12", t1="p14"),
    dict(type="icon", kind="train", geo=DEL, dy=-130, t0="w12:trains", t1="p14", r=62, fill=BLUE, world=32, rmin=44, rmax=84),
    dict(type="tag", text="KARACHI", geo=KAR, dx=-10, dy=60, t0="w13:karachi", t1="p14", size=44, rot=-4, mode="white"),
    dict(type="tag", text="DELHI", geo=DEL, dy=-250, t0="w13:delhi", t1="p14", size=44, rot=4, mode="white"),
    dict(type="tag", text="MUMBAI", geo=MUM, dx=-40, dy=60, t0="w13:mumbai", t1="p14", size=44, rot=-3, mode="white"),
    dict(type="arrow", a=dict(geo=KAR), b=dict(geo=DEL), gap=20, t0="w13:karachi", t1="p14", grow=0.7, color=(255, 255, 255)),
    dict(type="arrow", a=dict(geo=DEL), b=dict(geo=MUM), gap=20, t0="w13:delhi", t1="p14", grow=0.7, color=(255, 255, 255)),
    # ---- 14/15  one network, one ticket
    dict(type="tag", text="ONE RAILWAY NETWORK", screen=(360, 250), t0="w14:one", t1="p15", size=42, rot=-3, mode="blue"),
    dict(type="icon", kind="check", geo=DEL, dy=-130, t0="w15:one", t1="p16", r=62, fill=GREEN, world=32, rmin=44, rmax=84),
    dict(type="tag", text="ONE TICKET", screen=(360, 350), t0="w15:one", t1="p16", size=84, rot=4, mode="yellow"),
    # ---- 16-18  sister ports, Arabian Sea
    dict(type="icon", kind="ship", geo=KAR, dx=-70, dy=-20, t0="w16:karachi", t1="p19", r=58, fill=TEAL, world=40, rmin=40, rmax=84, bob=4),
    dict(type="icon", kind="ship", geo=MUM, dx=-70, dy=-20, t0="w16:mumbai", t1="p19", r=58, fill=TEAL, world=40, rmin=40, rmax=84, bob=4, phase=1.5),
    dict(type="tag", text="KARACHI", geo=KAR, dx=-30, dy=-130, t0="w16:karachi", t1="p19", size=48, rot=-4, mode="white"),
    dict(type="tag", text="MUMBAI", geo=MUM, dx=-30, dy=-130, t0="w16:mumbai", t1="p19", size=48, rot=4, mode="white"),
    dict(type="tag", text="ONE ECONOMY", screen=(360, 260), t0="p17", t1="p19", size=80, rot=-4, mode="blue"),
    dict(type="poly", coords=[(66.7, 24.7), (67.4, 24.0), (68.5, 23.5), (69.0, 22.3), (70.4, 20.9), (72.0, 20.8), (72.6, 20.5), (72.8, 19.1), (73.4, 17.0), (74.0, 14.8), (74.8, 12.8), (75.8, 10.5), (76.6, 8.8), (77.4, 8.1), (75.0, 6.5), (68.0, 6.5), (60.0, 9.0), (57.0, 14.0), (57.5, 18.5), (58.6, 20.6), (60.6, 22.6), (62.5, 24.7), (66.7, 25.0)], color=(70, 220, 240), line=(190, 250, 255), alpha=0.38, t0="w18:across", t1="p19", fade=0.4, glow=False),
    dict(type="arrow", a=dict(geo=KAR, dx=-60, dy=-20), b=dict(geo=MUM, dx=-60, dy=-20), gap=70, t0="w18:shipping", t1="p19", grow=1.0, color=(255, 255, 255)),
    dict(type="tag", text="ARABIAN SEA", geo=(65.0, 21.5), t0="w18:arabian", t1="p19", size=54, rot=-6, mode="white"),
    # ---- 19-24  cricket
    dict(type="icon", kind="ball", geo=(74.0, 26.0), t0="w19:cricket", t1="p21", r=70, fill=RED, world=22, rmin=50, rmax=90, bob=5),
    dict(type="tag", text="CRICKET", screen=(360, 250), t0="w19:and", t1="p20", size=104, rot=-5, mode="red"),
    dict(type="tag", text="ONE NATIONAL TEAM", screen=(360, 250), t0="w20:one", t1="p21", size=46, rot=4, mode="blue"),
    dict(type="tag", text="ONE BATTING LINEUP", screen=(360, 250), t0="w21:batting", t1="w22:lahore", size=44, rot=-3, mode="blue"),
    dict(type="badge", geo=LAH, t0="w22:lahore", t1="p24e", fade=0.4, r=44, world=24, exp=0.5, rmin=30, rmax=60, shape="circle", cap=(170, 40, 40)),
    dict(type="badge", geo=DEL, t0="w22:delhi", t1="p24e", fade=0.4, r=44, world=24, exp=0.5, rmin=30, rmax=60, shape="circle", cap=(40, 90, 170)),
    dict(type="badge", geo=MUM, t0="w22:mumbai", t1="p24e", fade=0.4, r=44, world=24, exp=0.5, rmin=30, rmax=60, shape="circle", cap=(30, 130, 70)),
    dict(type="tag", text="LAHORE", geo=LAH, dy=60, t0="w22:lahore", t1="p23", size=40, rot=-3, mode="white"),
    dict(type="tag", text="DELHI", geo=DEL, dy=60, t0="w22:delhi", t1="p23", size=40, rot=3, mode="white"),
    dict(type="tag", text="MUMBAI", geo=MUM, dy=60, t0="w22:mumbai", t1="p23", size=40, rot=-3, mode="white"),
    dict(type="arrow", a=dict(geo=LAH, dy=-70), b=dict(geo=DEL, dy=-70), gap=50, t0="w23:rivalry", t1="p25", grow=0.8, color=(214, 36, 46), width=6),
    dict(type="tag", text="CITY vs CITY", screen=(360, 250), t0="w24:your", t1="p25", size=88, rot=4, mode="red"),
    # ---- 25-27  Bollywood + Lahore studios
    dict(type="pin", geo=MUM, t0="p25", t1="p27"),
    dict(type="tag", text="BOLLYWOOD", geo=MUM, dy=-140, t0="w25:bollywood", t1="w25:lahore+0.2", size=72, rot=-5, mode="red"),
    dict(type="pin", geo=LAH, t0="w25:lahore", t1="p28"),
    dict(type="tag", text="LAHORE STUDIOS", geo=LAH, dy=-130, t0="w25:lahore", t1="p28", size=58, rot=4, mode="blue"),
    dict(type="tag", text="BOLLYWOOD", geo=MUM, dy=-60, t0="w25:lahore+0.2", t1="p28", size=44, rot=-3, mode="red"),
    dict(type="tag", text="ONE GIANT INDUSTRY", screen=(360, 250), t0="w26:one", t1="p28", size=44, rot=-3, mode="blue"),
    dict(type="counter", fmt="{n} MILLION", final_fmt="HUNDREDS OF MILLIONS", n0=100, n1=900, screen=(360, 350), c0="w27:audience", c1="w27:millions", t0="p27", t1="p28", size=52, mode="white", final_mode="yellow", rot=3),
    # ---- 28-30  Indus
    dict(type="poly", coords=[(81.5, 31.25), (79.5, 32.6), (77.7, 34.1), (77.5, 34.25), (75.7, 35.35), (74.7, 35.75), (73.6, 35.2), (72.9, 34.4), (72.3, 33.95), (71.6, 33.0), (70.9, 31.8), (70.8, 30.5), (69.8, 28.5), (68.9, 27.7), (68.3, 25.4), (67.6, 24.1),
                                      (67.4, 24.2), (68.1, 25.4), (68.7, 27.7), (69.6, 28.5), (70.6, 30.5), (70.7, 31.8), (71.4, 33.0), (72.1, 34.0), (72.7, 34.5), (73.4, 35.35), (74.7, 35.95), (75.7, 35.5), (77.4, 34.4), (77.7, 34.3), (79.4, 32.8), (81.4, 31.35)],
         color=(60, 200, 255), line=(190, 245, 255), alpha=0.75, t0="w28:indus", t1="p31", fade=0.6),
    dict(type="tag", text="INDUS RIVERS", screen=(360, 240), t0="w28:indus", t1="w29:by", size=76, rot=-4, mode="white"),
    dict(type="tag", text="ONE GOVERNMENT", screen=(360, 240), t0="w29:one", t1="p30", size=66, rot=3, mode="blue"),
    dict(type="tag", text="HIMALAYAS", geo=(77.0, 34.3), dy=-90, t0="w30:himalayas", t1="w30:arabian", size=54, rot=-4, mode="white"),
    dict(type="tag", text="ARABIAN SEA", geo=(66.2, 23.3), dy=-40, t0="w30:arabian", t1="p31", size=54, rot=4, mode="white"),
    # ---- 31-33  passport, weekend, no visa
    dict(type="icon", kind="passport", screen=(360, 430), t0="w31:one", t1="p32", r=70, fill=ROYAL),
    dict(type="tag", text="ONE PASSPORT", screen=(360, 250), t0="w31:one", t1="p32", size=72, rot=-4, mode="blue"),
    dict(type="pin", geo=LAH, t0="w32:lahore", t1="p34"),
    dict(type="tag", text="LAHORE", geo=LAH, dy=-80, t0="w32:lahore", t1="p34", size=58, rot=4, mode="white"),
    dict(type="tag", text="WEEKEND TRIP", screen=(360, 250), t0="w32:weekend", t1="p33", size=70, rot=-4, mode="yellow"),
    dict(type="icon", kind="passport", screen=(360, 430), t0="p33", t1="p34", r=70, fill=BLUE, fill_to=RED, t_change="w33:visa", slash_t0="w33:visa+0.2"),
    dict(type="tag", text="NO VISA NEEDED", screen=(360, 250), t0="p33", t1="p34", size=64, rot=4, mode="red"),
    # ---- 34/35  one flag on every border post
    dict(type="tag", text="ONE FLAG", screen=(360, 250), t0="w34:one", t1="p36", size=100, rot=-4, mode="blue"),
    dict(type="icon", kind="flag", geo=(74.57, 31.60), t0="w34:flag", t1="p36", r=34, fill=BLUE, world=26, rmin=24, rmax=40, bob=3),
    dict(type="icon", kind="flag", geo=(74.6, 32.8), t0="w34:flag+0.3", t1="p36", r=34, fill=BLUE, world=26, rmin=24, rmax=40, bob=3, phase=1),
    dict(type="icon", kind="flag", geo=(73.9, 29.9), t0="w34:over", t1="p36", r=34, fill=BLUE, world=26, rmin=24, rmax=40, bob=3, phase=2),
    dict(type="icon", kind="flag", geo=(71.2, 27.4), t0="w34:every", t1="p36", r=34, fill=BLUE, world=26, rmin=24, rmax=40, bob=3, phase=3),
    dict(type="icon", kind="flag", geo=(70.0, 25.6), t0="w34:border", t1="p36", r=34, fill=BLUE, world=26, rmin=24, rmax=40, bob=3, phase=4),
    dict(type="icon", kind="flag", geo=(68.6, 23.9), t0="w34:post", t1="p36", r=34, fill=BLUE, world=26, rmin=24, rmax=40, bob=3, phase=5),
    dict(type="tag", text="???", screen=(360, 340), t0="w35:nobody", t1="p36", size=150, rot=5, mode="yellow"),
    dict(type="tag", text="WHAT WOULD IT LOOK LIKE?", screen=(360, 250), t0="w35:what", t1="p36", size=34, rot=-3, mode="white"),
    # ---- 36-39  fantasy -> real life -> close on the map
    dict(type="tag", text="JUST A FANTASY", screen=(360, 250), t0="w36:just", t1="p37", size=62, rot=-4, mode="white"),
    dict(type="country", names=["India"], color=(255, 150, 40), alpha=0.50, t0="w37:real", t1="p38+0.8", fade=0.4),
    dict(type="country", names=["Pakistan"], color=(30, 170, 80), alpha=0.55, t0="w37:real", t1="p38+0.8", fade=0.4),
    dict(type="tag", text="REAL LIFE", screen=(360, 250), t0="w37:real", t1="p38", size=96, rot=4, mode="red"),
    dict(type="tag", text="A DIFFERENT ROAD", screen=(360, 370), t0="w37:different", t1="p38", size=56, rot=-4, mode="white"),
    dict(type="pin", geo=LAH, t0="w39:close", t1="p39e+0.4"),
    dict(type="pin", geo=AMR, t0="w39:close", t1="p39e+0.4"),
    dict(type="tag", text="LAHORE", geo=LAH, dx=-140, dy=-150, t0="w39:close", t1="p39e+0.4", size=52, rot=-5, mode="white"),
    dict(type="tag", text="AMRITSAR", geo=AMR, dx=140, dy=-150, t0="w39:close", t1="p39e+0.4", size=52, rot=5, mode="white"),
    dict(type="tag", text="50 KM", screen=(360, 300), t0="w39:neighbors", t1="p39e+0.4", size=100, rot=-4, mode="red"),
]

FINALE = dict(t0=60.45, pills=[("1.7 BILLION PEOPLE", 60.52), ("1 CURRENCY", 62.35), ("1 WHAT-IF", 63.08)],
              spin=(58, 14, 78, 26), spin_dur=3.4, route=False, show_route=False, home_pin=True)
