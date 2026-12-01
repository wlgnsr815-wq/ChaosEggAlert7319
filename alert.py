
import os
import random
import json
import urllib.request

WEBHOOK_URL = os.environ["DISCORD_WEBHOOK"]

eggs = [
    ("일반", 25),
    ("희귀", 30),
    ("에픽", 15),
    ("전설", 13.5),
    ("신화", 10),
    ("시크릿", 5),
    ("프리즈매틱", 1),
    ("디바인", 0.5),
]

for _ in range(30):
    rarity = random.choices(
        [egg[0] for egg in eggs],
        weights=[egg[1] for egg in eggs],
        k=1
    )[0]

    if rarity in ["시크릿", "프리즈매틱", "디바인"]:
        message = {
            "content": f"🥚 CHAOS INDEX 희귀 알 등장!\n등급: **{rarity}**"
        }

        data = json.dumps(message).encode("utf-8")
        request = urllib.request.Request(
            WEBHOOK_URL,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        urllib.request.urlopen(request)
