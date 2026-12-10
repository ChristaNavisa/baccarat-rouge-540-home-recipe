#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one DIY recipe recreating the Baccarat Rouge 540 scent at home
from its public notes to /output/entry.txt.

The recipe is an original inspired-by blend built on a
saffron-amberwood-balsam spine: saffron and jasmine on top, amberwood
(ambroxan) and ambergris (labdanum facet) in the heart, fir balsam,
cedar, sugar cane (ethyl maltol facet), ambroxan and oakmoss in the
base. Proportions are measured in drops (20 drops = 1 mL) and add up
to 108 drops = 5.4 mL of aromatics in a 30 mL bottle, i.e. an 18%
eau de parfum, macerated 4 weeks.
"""

import os

ENTRY = """The Spine Comes First
A home Baccarat Rouge 540. Build the spine first, then dress it.
The spine is saffron-amberwood-balsam: 2 drops saffron absolute 10% over 40 drops ambroxan 10% over 14 drops fir balsam absolute 50%. That ratio -- a whisper of saffron, a wall of amberwood, a bed of balsam -- is the whole scent. Get everything from a perfumery supplier (Eden Botanicals, Perfumer's Apprentice): also jasmine absolute 10%, labdanum 50%, cedarwood Virginia, ethyl maltol 10%, oakmoss absolute 10%, perfumer's alcohol, 30 mL amber spray bottle.
Blend base first: cedarwood 20 drops, fir balsam 14, labdanum 10, oakmoss 4. Heart: ambroxan 40, ethyl maltol 8. Top last: jasmine 10, saffron 2. 108 drops = 5.4 mL, 18%. Top up to 30 mL. Oakmoss lands at 0.07% pure, inside the IFRA 0.1% limit.
Macerate 4 weeks, cool and dark, shake weekly. Done when the saffron spark softens into warm amber on a strip. Wear 1-2 sprays; patch-test; store cool and dark, 12 months.
"""


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # not only white space. Fail loudly here rather than shipping an
    # invalid entry.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-1000 chars")
    if not ENTRY.strip():
        raise SystemExit("entry is only white space")
    ENTRY.encode("utf-8")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
