# Grok Article Pipeline

A small content pipeline built with Grok — research brief → outline → draft.

Built by an independent creator who runs a WeChat public account (tech explainers + AI-tool guides for beginners). This repo is the public, open-source version of the workflow I use every week.

## What it does

```bash
# No API key needed — see the full workflow skeleton
python3 pipeline.py "How beginners should choose AI tools" --dry-run

# With Grok (xAI API, OpenAI-compatible endpoint)
export XAI_API_KEY="xai-..."
python3 pipeline.py "How beginners should choose AI tools" --audience "university students" --goal "choose one AI tool without anxiety"
```

Given a topic, an audience, and a goal, it produces a Markdown file in three parts: a research brief, an outline, and a draft scaffold. The brief collects the key questions on the topic and a list of points still to look up; the outline and scaffold are starting points I edit from.

## Why Grok

- Grok models via the xAI API for research synthesis and long-form drafting
- Grok Build as the coding agent used to develop and iterate this tool
- Planned: Grok Imagine for article cover concepts, Grok Voice for narration drafts

## Project structure

```
pipeline.py          # CLI entry point (zero dependencies, stdlib only)
prompts.py           # System prompts for the three stages
examples/
  sample-output.md   # A real dry-run output for an AI-tools article
```

## Roadmap

- [x] Dry-run mode (no key required)
- [x] Grok API mode (xAI endpoint, configurable model)
- [ ] Source-fetching step for the research brief
- [ ] Cover-image step with Grok Imagine
- [ ] One-command publish draft export for WeChat

## 中文说明

这是我运营公众号时用的一个小工具：给一个选题，先生成调研简报，再出大纲，最后给出正文脚手架，我在这三份材料的基础上改稿。代码可直接运行，也欢迎拿去改成你自己的流程。

## License

MIT

## Related projects

- [miniapp-audit](https://github.com/yytedwin/miniapp-audit) — pre-launch security checker for WeChat mini programs
- [grok-code-reviewer](https://github.com/yytedwin/grok-code-reviewer) — Grok-powered code review CLI
- [frp-gateway-check](https://github.com/yytedwin/frp-gateway-check) — end-to-end checker for a local site exposed via cloud server + frp tunnel
