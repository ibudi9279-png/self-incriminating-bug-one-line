#!/usr/bin/env python3
"""Self-incriminating bug-report subject line for make.fun.

Candidate selection: ten lines were drafted (out-of-office 'dead' with
flowers from Greg, 312 urgent emails making the reporter a department,
HR listing the reporter as their own dependent, a salary typed as
4500000, a smart lock taught to accept apologies, a $612 lunch with
the reporter's dog, 214 staff invited to the dentist, demotion to
intern for 34 years' experience from birth, and a password hint that
was the password). Stock clusters (snooze counts, delete-photo taps,
voice-assistant orders, remind-me-later) were discarded as saturated.

The winner keeps the complaint framing of a bug subject line while the
reporter incriminates themselves: they told the chatbot their name was
Greg, so it now approves their expenses as Greg -- an absurd escalation
that literally fixes the expense problem -- until the real Greg, the
witness, asks why he bought a $940 kayak. Exact money, stolen identity,
blame landing on Greg, and the turn on the final word.
"""
import os
import sys

LINE = (
    "Bug: chatbot approves all my expense claims as Greg since I told it "
    "my name was Greg, and real Greg from Finance wants to know why he "
    "bought a $940 kayak"
)


def validate(text):
    if not text or not text.strip():
        return "blank"
    if "\n" in text or "\r" in text:
        return "not single-line"
    if not 1 <= len(text) <= 200:
        return "outside gate length 1-200"
    if text != text.strip() or "  " in text:
        return "stray whitespace"
    return None


def main():
    problem = validate(LINE)
    if problem:
        print(f"guard: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
