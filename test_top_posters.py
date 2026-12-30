"""Checks the Top Posters URLs written by translate_catalog. Run from the repo root: python test_top_posters.py"""
from urllib.parse import urlsplit, parse_qs
import translator

ORIGINAL = "https://images.metahub.space/poster/small/tt1/img"


def poster(tmdb_meta, original=ORIGINAL):
    catalog = {"metas": [{"id": "tt1", "type": "movie", "name": "x", "poster": original}]}
    out = translator.translate_catalog(catalog, [tmdb_meta], "1", "0", "0", "", "TP-key", "it-IT")
    url = urlsplit(out["metas"][0]["poster"])
    assert (url.netloc, url.path) == ("api.top-posters.com", "/TP-key/imdb/poster-default/tt1.jpg"), url
    return parse_qs(url.query)


# TMDB match: falls back to the translated TMDB poster
assert poster({"imdb_id": "tt1", "movie_results": [{"title": "x", "poster_path": "/a.jpg"}]}) == {
    "lang": ["it-IT"], "fallback_url": ["https://image.tmdb.org/t/p/w500/a.jpg"]}
# TMDB match without a poster, and no TMDB match: fall back to the addon's own poster
assert poster({"imdb_id": "tt1", "movie_results": [{"title": "x", "poster_path": None}]})["fallback_url"] == [ORIGINAL]
assert poster({"imdb_id": "tt1", "movie_results": []})["fallback_url"] == [ORIGINAL]
# Nothing to fall back to
assert "fallback_url" not in poster({"imdb_id": "tt1", "movie_results": []}, original=None)
print("ok")
