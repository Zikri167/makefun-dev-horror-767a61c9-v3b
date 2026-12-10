#!/usr/bin/env python3
"""Entry program for The One-Sentence Dev Horror Story."""

import os
import sys
from pathlib import Path

STORY_TEXT = (
    "We revoked her laptop on her last day, but her session token stayed alive "
    "for 214 days and the audit log shows it opening customer records every "
    "night at 2 AM."
)

SENTENCE_ENDINGS = (".", "?", "!")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_story(text):
    if not text:
        fail("story text must not be empty")

    if len(text) < 1 or len(text) > 200:
        fail("story text length must be between 1 and 200 characters")

    if text[0] == " " or text[-1] == " ":
        fail("story text must not start or end with a space")

    for character in text:
        code = ord(character)
        if character in ("\n", "\r", "\t") or code < 32 or code == 127:
            fail("story text must stay on one line without control characters")

    if "  " in text:
        fail("story text must use single spaces between words")

    for character in text:
        if character.isspace() and character != " ":
            fail("story text may only use ordinary spaces between words")

    words = text.split(" ")
    if any(word == "" for word in words):
        fail("story text must not contain empty words between spaces")

    if text[-1] not in SENTENCE_ENDINGS:
        fail("story text must end with a period, question mark, or exclamation mark")

    if len(text) >= 2 and text[-2] in SENTENCE_ENDINGS:
        fail("story text must end with exactly one sentence-ending mark")

    if len(text) >= 2 and text[-2] == " ":
        fail("the sentence-ending mark must touch the last word")

    body = text[:-1]
    for mark in SENTENCE_ENDINGS:
        if mark in body:
            fail("story text must not contain another sentence-ending mark in its body")


def resolve_output_path():
    configured = os.environ.get("ENTRY_OUTPUT_PATH", "")
    if configured:
        return Path(configured)
    return Path("/output/entry.txt")


def main():
    check_story(STORY_TEXT)
    destination = resolve_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(STORY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
