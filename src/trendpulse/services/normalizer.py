from __future__ import annotations

import re
import unicodedata

_HASHTAG_RE = re.compile(r"(?<!\w)#([\w\-]{2,80})", re.UNICODE)
_TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9\-]{2,}")
_STOPWORDS = {
    "about",
    "after",
    "again",
    "because",
    "before",
    "from",
    "have",
    "into",
    "just",
    "more",
    "new",
    "that",
    "their",
    "this",
    "video",
    "what",
    "when",
    "where",
    "with",
    "your",
}


def canonical_text(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold().strip()
    return re.sub(r"\s+", " ", value)


def normalize_hashtag(tag: str) -> str:
    return canonical_text(tag).lstrip("#").replace("_", "")


def extract_hashtags(text: str) -> list[str]:
    return list(dict.fromkeys(normalize_hashtag(match) for match in _HASHTAG_RE.findall(text)))


def extract_keywords(text: str, limit: int = 12) -> list[str]:
    words = _TOKEN_RE.findall(canonical_text(text))
    counts: dict[str, int] = {}
    for word in words:
        if word in _STOPWORDS:
            continue
        counts[word] = counts.get(word, 0) + 1
    ranked = sorted(counts, key=lambda item: (-counts[item], item))
    return ranked[:limit]
