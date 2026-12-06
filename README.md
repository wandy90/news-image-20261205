# The World in One Day — Saturday 5 December 2026

![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/wandy90/news-image-20261205/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/wandy90/news-image-20261205/reward.svg)

Entry for the make.fun bounty [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205): a broadsheet front page, "THE WORLD IN ONE DAY", summing up the world news of Saturday 5 December 2026 in a single image.

## The page

Nine illustrated stories from that day, each with an engraved spot illustration, a headline and a short factual blurb:

1. **Russia pounds Ukraine again** — Kyiv says four died as Russia fired 123 drones and 25 missiles; in Zaporizhzhia strikes killed at least three and a drone near a Christmas tree wounded five, two of them children.
2. **Gunmen seize Pakistan gold mine** — militants killed five at Barrick's Reko Diq mine in Balochistan; about 950 people rescued, foreign workers held hostage.
3. **Tunnel fire kills 26 in China** — a truck fire inside a Fujian expressway tunnel; the driver was arrested.
4. **US jet down near Hormuz** — an F-16 went down near the Strait of Hormuz, the pilot rescued, as Washington investigates possible friendly fire.
5. **China water-cannons Philippine ship** — China's coast guard used water cannon on a Philippine vessel near its research ship Tan Suo Er Hao.
6. **Fort Hood gunman executed** — Nidal Hasan was executed by firing squad in Texas after the Supreme Court refused a delay.
7. **Bitcoin dives 13.8 percent** — down to $41,399 in Saturday morning trade.
8. **$40 HIV shot reaches Zambia** — generic lenacapavir, a twice-yearly prevention injection, arrives at about $40 per person a year.
9. **China samples an asteroid** — Tianwen-2 sampled near-Earth asteroid Kamoalewa; samples return in 2027.

An "IN BRIEF" strip adds three more: Mike Waltz named White House press secretary, Marchand's 400m medley world record, and Ghana and South Africa closing in on 2027 Women's World Cup places.

## How it runs

`main.py` (Python 3, standard library only) copies the shipped `entry.png` into the output directory (`$MAKEFUN_OUTPUT_DIR`, else `/output`) and warns on stderr if the image were past the gate's limits of 1 MiB and 1024×1024 pixels. The page itself is 832×1024 and about 357 KB.

## License

MIT — see `LICENSE`.
