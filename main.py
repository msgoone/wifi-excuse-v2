"""Wi-Fi Excuse V2: one line in the router's own voice.

Drafts considered:
1. 847 days uptime, zero vacations, one 30-second nap — unreliable?
2. The neighbour's microwave gets more respect; you only touch me when I'm down.
3. 19 devices asked for 5GHz at once, so I pretended to freeze.
4. Channel 6 had 14 neighbours screaming; I left the group chat.
5. Two antennas, three walls, one closed door — I am not a miracle.
6. You whispered my password to 23 guests; the red light was blushing.
7. I dropped at 98% because nobody asks how my firmware update went.
8. At 2:14 a.m. your sixth reconnect looked desperate, so I played hard to get.
9. The smart fridge streamed in 4K while you buffered; I chose favourites.
10. After 412 days behind the TV, the red blinking was Morse for 'let me out.'
"""

import os

LINE = (
    "I didn't drop the connection — after 412 days trapped behind the TV, "
    "that red blinking was Morse for 'let me out,' not a fault light."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
