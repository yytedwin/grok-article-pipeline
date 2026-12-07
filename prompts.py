"""System prompts for the pipeline."""

RESEARCH_PROMPT = """You are a research assistant for a long-form article.
Topic: {topic}
Audience: {audience}
Goal: {goal}

Produce a research brief in Markdown with: the key questions on this
topic, the background material available (with sources noted where
available), and a list of information still to look up."""

OUTLINE_PROMPT = """Based on the research brief below, produce an article outline
in Markdown. Keep the stated audience and goal in view.

Brief:
{brief}"""

DRAFT_PROMPT = """Write a draft from this outline, in a first-person,
conversational tone.

Outline:
{outline}"""
