#!/usr/bin/env python3
"""Draw the news-image-20261127 entry: one 1024x1024 newspaper front page
summing up Friday 27 November 2026.

Every story below was reported on 27 November 2026 (wire and news-site
reports read on 28 November 2026). The picture is drawn with PIL only,
deterministically: same code, same bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 240)
INK = (24, 26, 34)
ACCENT = (163, 32, 40)
MUTED = (96, 100, 112)
RULE = (24, 26, 34)
TAG_BG = (24, 26, 34)
TAG_FG = (250, 247, 240)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


LEADS = [
    ("RUSSIA PASSES RECORD DEFENCE BUDGET",
     "Moscow approves $609bn for defence, the biggest since the Soviet era."),
    ("HOUTHIS HIT SAUDI REFINERY; STRIKES ON SANAA",
     "Aramco's Jazan plant is hit, one worker dies; coalition strikes 50 targets, intercepts missiles aimed at Riyadh."),
    ("155 RUSSIAN DRONES OVER UKRAINE OVERNIGHT",
     "110 downed, strikes hit 27 places, one dead in Zaporizhzhia; Estonia warns, NATO jets scramble."),
    ("EU LEADERS FAIL TO AGREE 2028-34 BUDGET",
     "24 states back a EUR 45bn loan for Ukraine in 2027; the final call waits until December."),
]

BRIEFS = [
    ("UKRAINE", "Zelensky: calling Putin 'friend' is like saying it of Hitler."),
    ("USA", "Trump says he asked Putin to pull back aggression in Europe."),
    ("GAZA", "Israeli strikes kill 10, incl. senior Hamas official Abu Nada."),
    ("IRAN", "AI video threatens Amazon, Microsoft and SpaceX."),
    ("KUWAIT", "Summons Iran's envoy after drone attack kills two."),
    ("HORMUZ", "Explosions on three tankers; Brent crude near $97.71."),
    ("TURKEY", "Ratifies Mecca defence pact with Pakistan, Saudi Arabia."),
    ("CONGO", "Ebola passes 12,000 cases, 5,904 deaths."),
    ("N. ZEALAND", "Final count deadlocks parliament, 65 of 130 seats."),
    ("SPAIN", "Snap election Sunday amid housing crisis."),
    ("SPAIN", "10 migrants die in boat tragedy off Canary Islands."),
    ("ITALY", "Bans burqas and niqabs in schools."),
    ("UK", "Man convicted of 14 attempted murders in train rampage."),
    ("UK", "Net migration lowest in almost 30 years."),
    ("FRANCE", "Depardieu to stand trial for rape after appeal loss."),
    ("CYBER", "Hackers breach US Air Force Cloud One platform."),
    ("TECH", "OpenAI sues Apple over trade secrets."),
    ("CHIPS", "Banned Nvidia Blackwell chips found in Shanghai."),
    ("MARKETS", "Anthropic shares jump 10% to $90.91, above IPO price."),
    ("TAIWAN", "Growth fastest in ~50 years on AI demand."),
    ("CHINA", "Five-year defence education plan through 2030."),
    ("MYANMAR", "Junta rejects some ICJ Rohingya genocide orders."),
    ("UKRAINE", "Laser downs Russian jet drone for first time."),
    ("PAKISTAN", "Karachi collapse toll 7, 14 still missing."),
    ("BRAZIL", "Lula picks Bradesco chairman as finance minister."),
    ("PUERTO RICO", "Thousands march over soaring power bills."),
    ("USA", "Trade deficit widens a fourth month; Black Friday sales."),
    ("USA", "Thanksgiving storm cuts power, snarls East Coast flights."),
    ("DEFENCE", "US Army fields first Dark Eagle hypersonic battery."),
    ("AVIATION", "Norse Atlantic suspends flights as fuel prices bite."),
    ("SCIENCE", "Rivers' largest synchronised water decline since 1991."),
    ("CLIMATE", "Very strong El Nino (+3.3C) to last into early 2027."),
    ("SPACE", "FCC clears SpaceX million-satellite data-centre plan."),
    ("FOOTBALL", "Real Madrid beat PSV 5-1 in Champions League."),
    ("F1", "Antonelli tops Qatar GP first practice."),
    ("CRICKET", "England beat Australia at Gabba, lead series 2-1."),
    ("CHESS", "Gukesh-Sindarov Game 3 drawn; title match level."),
    ("TENNIS", "Spain beat Austria 2-0, reach Davis Cup semis."),
    ("SPORT", "FIFA: data stolen in criminal cyberattack."),
    ("HOCKEY", "India women beat Malaysia 6-2, reach final."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26

    # Masthead
    d.rectangle([M, M, W - M, M + 6], fill=ACCENT)
    d.text((W / 2, M + 14), "THE DAY IN BRIEF", font=font(SERIF_B, 50), fill=INK, anchor="ma")
    d.text((W / 2, M + 76), "FRIDAY · 27 NOVEMBER 2026", font=font(SANS_B, 28), fill=ACCENT, anchor="ma")
    d.text((W / 2, M + 112), "One day of world news, as reported that day", font=font(SANS, 16), fill=MUTED, anchor="ma")
    y = M + 140
    d.line([M, y, W - M, y], fill=RULE, width=3)
    y += 12

    # Lead stories, two columns
    col_w = (W - 2 * M - 24) // 2
    lead_h_f = font(SERIF_B, 23)
    lead_b_f = font(SANS, 17)
    col_y = [y, y]
    for i, (head, deck) in enumerate(LEADS):
        c = i % 2
        x = M + c * (col_w + 24)
        cy = col_y[c]
        for line in wrap(d, head, lead_h_f, col_w):
            d.text((x, cy), line, font=lead_h_f, fill=INK)
            cy += 27
        for line in wrap(d, deck, lead_b_f, col_w):
            d.text((x, cy), line, font=lead_b_f, fill=(52, 56, 68))
            cy += 21
        col_y[c] = cy + 10
    y = max(col_y) + 2
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 10

    # Briefs in four columns with region tags
    tag_f = font(SANS_B, 11)
    brief_f = font(SANS, 14.5)
    bcol_w = (W - 2 * M - 3 * 16) // 4
    # Greedy balance: each brief goes to the currently shortest column,
    # estimated by wrapped line count.
    cols = [[], [], [], []]
    heights = [0, 0, 0, 0]
    for tag, text in BRIEFS:
        tw = d.textlength(tag, font=tag_f) + 9
        est = 18 + 17 * max(0, len(wrap(d, text, brief_f, bcol_w - tw - 6)) - 1) + 6
        c = heights.index(min(heights))
        cols[c].append((tag, text))
        heights[c] += est
    bottoms = []
    for c in range(4):
        x = M + c * (bcol_w + 16)
        cy = y
        for tag, text in cols[c]:
            tw = d.textlength(tag, font=tag_f) + 9
            d.rounded_rectangle([x, cy, x + tw, cy + 16], radius=3, fill=TAG_BG)
            d.text((x + 4.5, cy + 2), tag, font=tag_f, fill=TAG_FG)
            lines = wrap(d, text, brief_f, bcol_w - tw - 6)
            if lines:
                d.text((x + tw + 6, cy + 1), lines[0], font=brief_f, fill=INK)
            cy += 18
            for line in lines[1:]:
                d.text((x, cy), line, font=brief_f, fill=INK)
                cy += 17
            cy += 4
        bottoms.append(cy)

    # Footer
    fy = H - M - 36
    d.line([M, fy, W - M, fy], fill=RULE, width=2)
    foot_f = font(SANS, 14)
    d.text((W / 2, fy + 8), "Reports of Friday 27 November 2026 · wire and news-site reporting read 28 November 2026",
           font=foot_f, fill=MUTED, anchor="ma")
    d.text((W / 2, fy + 27), "War in Europe and the Middle East, an EU budget standoff, a deadlocked New Zealand vote, a very strong El Nino.",
           font=foot_f, fill=MUTED, anchor="ma")

    print("briefs bottoms:", bottoms, "footer at", fy)
    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
