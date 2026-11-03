import pytest

# Skip spacy-dependent modules when spacy is not available (optional extra)
collect_ignore = []

try:
    import spacy
except ImportError:
    collect_ignore.append("gismo/sentencizer.py")

# Doctests that query DBLP online. DBLP has tightened its download rules:
# skip them until gismo's online DBLP access is patched.
DBLP_ONLINE_DOCTESTS = {
    "gismo.datasets.dblp.url2source",
    "gismo.datasets.dblp.Dblp.build",
    "gismo.gismo.XGismo",
}


def pytest_collection_modifyitems(config, items):
    skip_dblp = pytest.mark.skip(reason="DBLP online access restricted")
    for item in items:
        if item.name in DBLP_ONLINE_DOCTESTS:
            item.add_marker(skip_dblp)
