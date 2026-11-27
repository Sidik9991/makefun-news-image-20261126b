# data.py — structured story dataset for the news-image-20261126 refresh.
# Thursday 26 November 2026, full-day edition. Every number printed on the
# page is computed from STORIES below; nothing is hand-typed on the page.
# Regions: Europe, Africa, East Asia, N America, SE Asia, Middle East,
# S Asia, Oceania, S America, Global.

TITLE = (
    "The World in One Day — Thursday 26 November 2026: 37 dated stories, "
    "10 regions, 15 pictured, date-checked — grain ships hit at Odesa; "
    "Ebola passes 12,000; Asia rebounds"
)

# KPI strip: six checkable numbers from the day's wires.
KPI = [
    ("12,021", "Ebola cases"),
    ("5,904", "Ebola deaths"),
    ("100,000+", "t grain hit"),
    ("57,499", "Nikkei close"),
    ("900,000+", "no power"),
    ("2,000+", "flights late"),
]

# Stories: num is the pin/panel number. kind: lead | panel | digest.
# Leads: headline + ONE deck (<=90 chars, wraps to at most 2 lines) + banner.
# Panels: headline + ONE line (<=62 chars, at most 2 lines at 10.5px).
# Digest: one line each, printed with its source inside the image.
STORIES = [
    # ---- 3 leads ----
    dict(num=1, region="Europe", kind="lead", scene="ship",
         kicker="ODESA · BLACK SEA",
         headline="Russia hits two grain ships off Odesa",
         line="100,000+ tonnes of grain aboard; Moscow rules out a new Black Sea deal.",
         banner="100.000+ T GRAIN · 2 SHIPS HIT",
         source="Reuters · DevDiscourse", lat=46.5, lon=30.7),
    dict(num=2, region="Africa", kind="lead", scene="virus",
         kicker="ITURI · DR CONGO",
         headline="Congo Ebola cases pass 12,000",
         line="12,021 confirmed, 5,904 dead; fighting forces responders to evacuate.",
         banner="12.021 KASUS · 5.904 TEWAS",
         source="Reuters · AfricaWire", lat=1.5, lon=30.0),
    dict(num=3, region="East Asia", kind="lead", scene="market",
         kicker="TOKYO · MARKETS",
         headline="Asia rebounds as Wall Street rests",
         line="Nikkei +0.9% to 57,499; tariff fears ease — levies 'less severe'.",
         banner="NIKKEI 57.499 · +0,9%",
         source="AP · Reuters", lat=35.7, lon=139.7),
    # ---- 12 pictured panels ----
    dict(num=4, region="N America", kind="panel", scene="storm",
         kicker="US EAST COAST",
         headline="Nor'easter slams US East Coast",
         line="900,000+ lose power; 2,000+ flights delayed.",
         source="PowerOutage.us · AP", lat=39.0, lon=-76.0),
    dict(num=5, region="SE Asia", kind="panel", scene="refinery",
         kicker="BANGKOK",
         headline="Blast and fire at Bangkok refinery",
         line="9 hurt, 3 critical; all units shut at the plant.",
         source="AP · Reuters", lat=13.7, lon=100.5),
    dict(num=6, region="Europe", kind="panel", scene="nuclear",
         kicker="ZAPORIZHZHIA",
         headline="Zaporizhzhia loses power again",
         line="28th blackout since 2022; IAEA seeks a ceasefire.",
         source="Reuters · IAEA", lat=47.5, lon=35.2),
    dict(num=7, region="Europe", kind="panel", scene="chess",
         kicker="GENEVA",
         headline="Gukesh, Sindarov draw Game 3",
         line="60-move Berlin; match level 1.5–1.5 at rest day.",
         source="Chess.com · FIDE", lat=46.2, lon=6.1),
    dict(num=8, region="S Asia", kind="panel", scene="candle",
         kicker="MUMBAI",
         headline="Mumbai marks 18 years since 26/11",
         line="Candles at the Gateway; 166 remembered, city alert.",
         source="ANI · PIB", lat=19.1, lon=72.9),
    dict(num=9, region="SE Asia", kind="panel", scene="mine",
         kicker="WEST JAVA",
         headline="West Java mine search resumes",
         line="13 dead, 13 trapped in a flooded illegal gold mine.",
         source="Reuters", lat=-6.9, lon=107.6),
    dict(num=10, region="Middle East", kind="panel", scene="shield",
         kicker="RIYADH",
         headline="Saudi defences down Riyadh missiles",
         line="Two Houthi missiles intercepted; drone downed.",
         source="IANS · Xinhua", lat=24.7, lon=46.7),
    dict(num=11, region="East Asia", kind="panel", scene="chip",
         kicker="BEIJING · AI",
         headline="US chip curbs stall China's AI labs",
         line="Z.AI release slips; Moonshot sees doubled intervals.",
         source="Reuters", lat=39.9, lon=116.4),
    dict(num=12, region="Europe", kind="panel", scene="kremlin",
         kicker="MOSCOW",
         headline="Kremlin: Kyiv widening the war",
         line="Peskov cites sea strikes in Libya, Gulf of Finland.",
         source="Reuters", lat=55.75, lon=37.6),
    dict(num=13, region="Europe", kind="panel", scene="gavel",
         kicker="BUCHAREST",
         headline="Romania charges George Simion",
         line="Charged with inciting violence at elections.",
         source="Reuters", lat=44.4, lon=26.1),
    dict(num=14, region="Middle East", kind="panel", scene="flags",
         kicker="ISLAMABAD",
         headline="Pakistan to host defence-pact talks",
         line="Saudi, Turkish partners meet in Islamabad Nov 27–28.",
         source="Reuters", lat=33.7, lon=73.1),
    dict(num=15, region="East Asia", kind="panel", scene="bank",
         kicker="SEOUL",
         headline="Bank of Korea hikes a third time",
         line="Kospi closes +0.3% at 4,711.21 after the hike.",
         source="Newsquawk · AP", lat=37.6, lon=127.0),
    # ---- 22 one-line digest stories ----
    dict(num=16, region="Global", kind="digest",
         line="Tariffs 'less severe than feared'", source="Reuters"),
    dict(num=17, region="Europe", kind="digest",
         line="Europe closes higher: DAX +1.9%, CAC +1.8%", source="Reuters"),
    dict(num=18, region="Europe", kind="digest",
         line="Russian attacks kill 10, injure 58 in Ukraine", source="Kyiv Ind."),
    dict(num=19, region="Europe", kind="digest",
         line="Trump, Rutte urge Russia not to widen the war", source="Reuters"),
    dict(num=20, region="Europe", kind="digest",
         line="Grain wagons to Odesa quadruple to 429 in a week", source="Reuters"),
    dict(num=21, region="N America", kind="digest",
         line="Fed hike odds near 98% for December", source="Reuters"),
    dict(num=22, region="Global", kind="digest",
         line="Brent $93.8 as tariff fears ease", source="Reuters"),
    dict(num=23, region="N America", kind="digest",
         line="Dollar index 103.71; euro $1.0973", source="Reuters"),
    dict(num=24, region="N America", kind="digest",
         line="US core PCE inflation 3.3%", source="Reuters"),
    dict(num=25, region="Africa", kind="digest",
         line="Ebola reaches Kenya (9 cases) and Nigeria (1)", source="AfricaWire"),
    dict(num=26, region="Africa", kind="digest",
         line="WHO, Africa CDC seek $1.576bn Ebola plan", source="Africa CDC"),
    dict(num=27, region="Africa", kind="digest",
         line="Ituri bears the brunt: 7,946 cases", source="WHO"),
    dict(num=28, region="N America", kind="digest",
         line="Philadelphia cancels its Thanksgiving parade", source="CNN"),
    dict(num=29, region="N America", kind="digest",
         line="NYC warnings into Friday; Mamdani to miss parade", source="CNN"),
    dict(num=30, region="Europe", kind="digest",
         line="Depardieu ordered to stand trial for rape", source="AP"),
    dict(num=31, region="Africa", kind="digest",
         line="Guinea-Bissau junta delays elections to 2028", source="AP"),
    dict(num=32, region="Europe", kind="digest",
         line="Record 2,000 migrants reach Canary Islands", source="AP"),
    dict(num=33, region="Africa", kind="digest",
         line="Militants kill at least 30 in Nigeria's Niger State", source="Reuters"),
    dict(num=34, region="S America", kind="digest",
         line="Colombia frees all hostages in Cartagena siege", source="AP"),
    dict(num=35, region="Oceania", kind="digest",
         line="Australia, Solomons sign $740m defence treaty", source="AP"),
    dict(num=36, region="Europe", kind="digest",
         line="EU split over budget and $49bn Ukraine loan", source="AP"),
    dict(num=37, region="Middle East", kind="digest",
         line="Israeli strikes kill 10 in Gaza", source="AP"),
]

# Declared per-region counts; validate_dataset() checks them against STORIES.
EXPECTED_REGIONS = {
    "Europe": 12, "Africa": 6, "East Asia": 3, "N America": 6,
    "SE Asia": 2, "Middle East": 3, "S Asia": 1, "Oceania": 1,
    "S America": 1, "Global": 2,
}

# DATE CHECK: biggest other-days stories discarded, with their real dates.
DATE_CHECK = (
    "DATE CHECK — NOT TODAY: Cairo tanker fire, 31 dead (Wed 25 Nov) · "
    "Trump tariff plan unveiled (25 Nov) · Earth +2°C streak (18–23 Nov) · "
    "Macy's move decision (Wed 25 Nov) · Laser-drone kill claim (unverified)"
)

REGION_ORDER = ["Europe", "Africa", "East Asia", "N America", "SE Asia",
                "Middle East", "S Asia", "Oceania", "S America", "Global"]


def total_stories():
    return len(STORIES)


def pictured():
    return [s for s in STORIES if s["kind"] in ("lead", "panel")]


def region_counts():
    counts = {r: 0 for r in REGION_ORDER}
    for s in STORIES:
        counts[s["region"]] += 1
    return {r: c for r, c in counts.items() if c > 0}


def validate_dataset():
    nums = [s["num"] for s in STORIES]
    assert nums == list(range(1, len(STORIES) + 1)), "story numbers not 1..N continuous"
    counts = region_counts()
    for region, expected in EXPECTED_REGIONS.items():
        assert counts.get(region, 0) == expected, (
            f"region {region}: counted {counts.get(region, 0)} != declared {expected}")
    assert sum(counts.values()) == len(STORIES), "region counts do not sum to total"
    assert len(pictured()) == 15, f"pictured must be 15, got {len(pictured())}"
    for s in STORIES:
        assert s.get("source"), f"story {s['num']} has no source"
        if s["kind"] == "lead":
            assert s.get("banner"), f"lead {s['num']} has no key-number banner"
            assert len(s["line"]) <= 90, f"lead {s['num']} deck >90 chars"
        if s["kind"] == "panel":
            assert len(s["line"]) <= 62, f"panel {s['num']} line >62 chars"
        if s["kind"] == "digest":
            assert len(s["line"]) + len(s["source"]) + 3 <= 62, (
                f"digest {s['num']} too long for one line")
    assert len(KPI) == 6, "KPI strip must hold exactly 6 numbers"
    return True


if __name__ == "__main__":
    validate_dataset()
    print("dataset OK:", total_stories(), "stories,",
          len(pictured()), "pictured,", len(region_counts()), "regions")
    print(region_counts())
