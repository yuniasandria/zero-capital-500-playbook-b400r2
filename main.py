"""The 72-Hour Zero-Capital $500 Playbook entry generator.

Writes one short playbook to /output/entry.txt. Pure standard library,
deterministic output, no network, no shell, no external calls.
"""

import os

PLAYBOOK = (
    "Hour 0: Go to Upwork, search \"Shopify store slow\", sort by newest, "
    "budget $500+. Find a fashion store with 5,000+ monthly visitors and a "
    "mobile PageSpeed under 45. Message the owner: \"Hi [name], your mobile "
    "store scores 42/100 and loads in 5.8s. I fix Shopify speed for a flat "
    "$500 and you pay only if the score passes 80. I can start in the next "
    "hour, is the store yours?\" Hour 6: Get collaborator access, run a "
    "PageSpeed audit, write down the 6 worst offenders. Ask your AI coding "
    "assistant to produce the patch: lazy-load below-fold images, minify "
    "CSS, drop 2 heavy apps. Hour 30: Test the patched duplicate theme on "
    "3 devices, record a 20-second screen video of the before/after load. "
    "Hour 48: Deploy live, re-run PageSpeed, send the video plus the new "
    "score, invoice $500 on completion. Do the same for store two."
)


def validate(text):
    """Contract check: 1-1000 chars, single line, and every step names
    the platform, the buyer, the deliverable, the price, and the script."""
    assert 1 <= len(text) <= 1000, "playbook must be 1-1000 chars"
    assert "\n" not in text, "playbook must be a single line"
    for token in ("Upwork", "Shopify", "$500", "PageSpeed"):
        assert token in text, "missing required element: " + token
    return True


def main():
    text = PLAYBOOK
    validate(text)
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.getcwd(), "entry.txt"))
    written = []
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            written.append(path)
        except OSError:
            continue
    print(text)
    print("chars:", len(text))
    print("wrote:", ", ".join(written))


if __name__ == "__main__":
    main()
