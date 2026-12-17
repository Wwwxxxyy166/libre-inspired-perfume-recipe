import os

# Lavender, citrus, white flowers, warm musk: 30 grams, kitchen scale.
ENTRY = """Libre-Inspired Lavender Perfume (30g bottle; original interpretation, not the proprietary formula)
Weigh into a clean glass bottle: perfumer's alcohol 24.0g. Add lavender oil 1.2g (top and heart), mandarin oil 0.6g, blackcurrant bud absolute 0.2g, petitgrain oil 0.4g, orange blossom absolute 0.7g, jasmine absolute 0.5g, white musk fragrance oil 0.8g, vanilla absolute 0.6g, cedarwood oil 0.6g, ambergris accord (ambroxan) 0.4g.
Cap and shake 1 minute. Macerate in a dark cupboard 2-4 weeks, shaking gently every 2-3 days; citrus softens and lavender turns creamy. Rest 24h, then spray. Opens bright citrus-lavender, blooms white-floral, dries warm musky vanilla-cedar.
Safety: patch-test one spray on your inner elbow and wait 24h; stop if irritated, keep away from eyes and flame."""
LIMIT = 800

assert 1 <= len(ENTRY) <= LIMIT

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
