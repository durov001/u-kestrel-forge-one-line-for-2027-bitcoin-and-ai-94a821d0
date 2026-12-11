"""The First Agent Phishing Loss — make.fun entry for One Line for 2027: Bitcoin and AI.

Writes one line (154 characters) to /output/entry.txt:
a plain-confidence forecast that the first AI-agent Bitcoin loss
will be a phishing email, discovered on-chain, not by the agent.
"""

import os

LINE = "By Dec 2027 (65%): an AI agent will lose its first 0.1 BTC to a phishing email, and its owner will learn about it from the blockchain, not from the agent."

# Gate: the entry must be 1..200 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
