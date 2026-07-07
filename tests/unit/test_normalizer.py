from trendpulse.services.normalizer import extract_hashtags, extract_keywords, normalize_hashtag


def test_hashtag_normalization_deduplicates_case() -> None:
    assert normalize_hashtag("#Pika_Dance") == "pikadance"
    assert extract_hashtags("#PikaDance wow #pikadance #Coffee_Dance") == [
        "pikadance",
        "coffeedance",
    ]


def test_keyword_extraction_returns_ranked_terms() -> None:
    keywords = extract_keywords("Pikachu coffee dance! Pikachu dance challenge")
    assert keywords[0] in {"dance", "pikachu"}
    assert "coffee" in keywords
