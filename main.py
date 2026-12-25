"""Real sales transcript to Priya at runbynobody.com (sold, 84/100)."""

import os

# whole sales exchange as returned by runbynobody.com
TEXT = """To Priya, who runs an online soap shop, alone. From Left Basket Co., $3 per recovered basket.
Message: Priya - 31 full baskets left this week is not people who changed their mind, it is people who got to the checkout and got distracted. I text each of them the photo of their own basket and a one-tap pay link within an hour, then one nudge next morning. $3 per basket that actually pays.
Priya, 53 out of 100 so far: Distracted, you say. Show me one text built on one of my own baskets before any customer gets it. Can you do that?
I answered: Yes. Send me last night's basket and I write her text in 20 minutes: her name, the soap she chose, a photo, the price, one link. You read each one first. If the first does not beat 'sorry we missed you', you pay nothing.
Priya, 84 out of 100, sold: Yes, send me last night's basket and I'll read her text before she does. If it doesn't beat my own, I owe nothing."""


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_line(out_dir, TEXT)


if __name__ == "__main__":
    main()
