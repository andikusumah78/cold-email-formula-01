"""Cold email formula any sales team can send: writes the entry text."""

import os

ENTRY = """SUBJECT (pick one):
1. [FirstName], quick idea for [Company]
2. [Result] without [pain]?
3. Saw [trigger] - worth a look?
4. 15 min to cut [cost] at [Company]?
5. How [similar company] got [metric]

Hi [FirstName] - saw [Company] just [trigger: hired / launched / expanded]. Teams like yours use [Product] to [specific result] without [common pain].

Most [roles] tell us [pain] eats [X hours / $Y] every week. [Product] fixes that by [one-line how], and [similar company] saw [metric] in [timeframe].

Open to a 15-minute look [day] at [time] or [day] at [time]? I will show exactly how it would work for [Company] - and if it is not a fit, I will close the loop.

[Your name], [Title]
P.S. Prefer email? Reply "send" and I will share a 2-minute teardown.

FOLLOW-UP (3 days later)
Subject: Re: [subject above]
Hi [FirstName], floating this up - still worth seeing how [Product] could [result] for [Company]? A simple yes or no helps me either way. - [Your name]
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
