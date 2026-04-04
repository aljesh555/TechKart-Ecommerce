"""
TechKart Recommendation Engine
================================
Content-based filtering using TF-IDF + cosine similarity for text fields
and structured comparison for specifications and price.

Weights:
    Tags          → 30%
    Name          → 20%
    Description   → 20%
    Specifications → 20%
    Price         → 10%
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .models import Product


# ── Helpers ───────────────────────────────────────────────────────────────────

def _text_similarity(text_a: str, text_b: str) -> float:
    """
    Compute cosine similarity between two text strings using TF-IDF.
    Returns a float between 0.0 and 1.0.
    """
    text_a = (text_a or "").strip()
    text_b = (text_b or "").strip()

    # If either text is empty, no similarity
    if not text_a or not text_b:
        return 0.0

    try:
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform([text_a, text_b])
        score = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0]
        return float(score)
    except Exception:
        return 0.0


def _spec_similarity(specs_a: dict, specs_b: dict) -> float:
    """
    Compare two specification dicts by matching key-value pairs.
    Score = matching pairs / total unique pairs across both dicts.
    Returns a float between 0.0 and 1.0.
    """
    if not specs_a or not specs_b:
        return 0.0

    # Normalize keys and values to lowercase strings for fair comparison
    def normalize(specs):
        return {
            str(k).lower().strip(): str(v).lower().strip()
            for k, v in specs.items()
        }

    a = normalize(specs_a)
    b = normalize(specs_b)

    all_keys = set(a.keys()) | set(b.keys())
    if not all_keys:
        return 0.0

    matches = sum(
        1 for key in all_keys
        if key in a and key in b and a[key] == b[key]
    )

    return matches / len(all_keys)


def _price_similarity(price_a, price_b, all_prices: list) -> float:
    """
    Compute normalized price proximity.
    Products with similar prices score close to 1.0.
    Returns a float between 0.0 and 1.0.
    """
    if not all_prices or len(all_prices) < 2:
        return 1.0

    price_range = float(max(all_prices) - min(all_prices))

    if price_range == 0:
        return 1.0

    diff = abs(float(price_a) - float(price_b))
    return 1.0 - (diff / price_range)


# ── Main Function ─────────────────────────────────────────────────────────────

def get_recommendations(product: Product, count: int = 4) -> list:
    """
    Return the top `count` recommended products for the given product,
    ranked by weighted similarity score.

    Weights:
        tags          → 30%
        name          → 20%
        description   → 20%
        specifications → 20%
        price         → 10%
    """

    # Fetch all other products (exclude the current one)
    candidates = Product.objects.exclude(id=product.id).select_related('category')

    if not candidates.exists():
        return []

    # Precompute all prices for normalization
    all_prices = list(candidates.values_list('price', flat=True))
    all_prices.append(product.price)

    scored = []

    for candidate in candidates:

        # ── 1. Tags similarity (30%) ──────────────────────────────────────────
        tag_score = _text_similarity(product.tags, candidate.tags)

        # ── 2. Name similarity (20%) ──────────────────────────────────────────
        name_score = _text_similarity(product.name, candidate.name)

        # ── 3. Description similarity (20%) ───────────────────────────────────
        desc_score = _text_similarity(product.description, candidate.description)

        # ── 4. Specifications similarity (20%) ────────────────────────────────
        spec_score = _spec_similarity(
            product.specifications,
            candidate.specifications
        )

        # ── 5. Price similarity (10%) ─────────────────────────────────────────
        price_score = _price_similarity(product.price, candidate.price, all_prices)

        # ── Weighted total ────────────────────────────────────────────────────
        total_score = (
            tag_score   * 0.30 +
            name_score  * 0.20 +
            desc_score  * 0.20 +
            spec_score  * 0.20 +
            price_score * 0.10
        )

        scored.append((candidate, round(total_score, 4)))

    # Sort by score descending, return top `count`
    scored.sort(key=lambda x: x[1], reverse=True)

    return [product for product, score in scored[:count]]