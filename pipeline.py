#!/usr/bin/env python3
"""Grok Article Pipeline: research brief -> outline -> draft scaffold.

Zero dependencies. Dry-run works without an API key; live mode calls the
xAI (Grok) API via its OpenAI-compatible endpoint using only urllib.
"""
import argparse, json, os, sys, urllib.request
from prompts import RESEARCH_PROMPT, OUTLINE_PROMPT, DRAFT_PROMPT

API_URL = "https://api.x.ai/v1/chat/completions"
DEFAULT_MODEL = os.environ.get("GROK_MODEL", "grok-4.5")


def call_grok(prompt: str, api_key: str) -> str:
    body = json.dumps({
        "model": DEFAULT_MODEL,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req = urllib.request.Request(API_URL, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    })
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"]


def dry_run(topic: str, audience: str, goal: str) -> str:
    return f"""# Research Brief — {topic}

- **Audience:** {audience}
- **Goal:** {goal}

## Key questions
1. What does the audience actually struggle with on this topic?
2. What are the mainstream options, and how do they differ in practice?
3. Which claims about this topic are commonly repeated but poorly sourced?

## Background notes
- Background material on the topic goes here, with sources noted alongside.

## Still to look up
- [ ] Usage / market numbers, with source and date
- [ ] Current pricing and free-tier limits, from official pages
- [ ] At least one first-hand example from the author

# Outline
1. Open with a real, personal moment of confusion or failure
2. Name the core misconception
3. Compare options by scenario, not by feature list
4. Give a concrete, repeatable workflow
5. Close with a question for readers

# Draft scaffold
> The draft is written from the outline above, using the brief as background.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Grok Article Pipeline")
    ap.add_argument("topic")
    ap.add_argument("--audience", default="beginners")
    ap.add_argument("--goal", default="understand the topic and act on it")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the workflow skeleton without calling the API")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    if args.dry_run:
        result = dry_run(args.topic, args.audience, args.goal)
    else:
        key = os.environ.get("XAI_API_KEY", "")
        if not key:
            print("XAI_API_KEY not set. Use --dry-run, or set the key.", file=sys.stderr)
            return 2
        brief = call_grok(RESEARCH_PROMPT.format(
            topic=args.topic, audience=args.audience, goal=args.goal), key)
        outline = call_grok(OUTLINE_PROMPT.format(brief=brief), key)
        draft = call_grok(DRAFT_PROMPT.format(outline=outline), key)
        result = f"{brief}\n\n---\n\n{outline}\n\n---\n\n{draft}\n"

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Wrote {args.out}")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
