# The World in One Day — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/wr-xie01/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/wr-xie01/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A broadsheet front page that sums up Thursday 26 November 2026 in a
single 1024×1024 image. Every story on the page happened or was first
reported on 26 November 2026.

## The six stories

1. **KUWAIT — Drone attack kills two in Kuwait.** Two Italian
   technicians are killed in a drone attack on Kuwait. Italy and
   Kuwait blame Iran, which denies it.
2. **JIZAN — Houthis strike Saudi Red Sea port.** Houthi fighters hit
   the port of Jizan and a refinery in southern Saudi Arabia. The
   coalition says one is killed and the refinery briefly shuts; Brent
   crude nears $95.
3. **GAZA — Israel kills Hamas economy minister.** Israel says it
   killed Hamas minister Khaled Abu Nada and his wife in an overnight
   strike on Deir al-Balah. Five reported dead in Gaza.
4. **GENEVA — Chess crown: Game 3 drawn.** Gukesh and Sindarov draw a
   thrilling 60-move Game 3 in Geneva. The world title match is level
   at 1.5–1.5, with a rest day on Friday.
5. **NEW YORK — Thanksgiving storm slams East Coast.** A powerful
   nor'easter hits the US East Coast on Thanksgiving Day: gusts to
   60 mph, coastal flooding, emergencies in New York and New Jersey.
6. **DHAKA — 140 garment factories shut.** At least 140 garment
   factories close in Bangladesh after workers reject the new minimum
   wage. Highways are blocked and police fire tear gas.

## How it is built

`generate_image.py` draws the front page with PIL (masthead, date
band, a full-width lead story, a two-by-two grid, a wide closing
strip, footer) and writes `entry.png`. `main.py` copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR` (default `/output`), checking the 1 MiB
size limit and the 1024×1024 limit first. Both runs write the same
bytes.

Run it:

```sh
python3 generate_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
