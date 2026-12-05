"""syag - extract · build · cluster · analyze · report."""


def __getattr__(name):
    # Lazy imports so `syag install` works before heavy deps are in place.
    _map = {
        "extract": ("syag.extract", "extract"),
        "collect_files": ("syag.extract", "collect_files"),
        "build_from_json": ("syag.build", "build_from_json"),
        "cluster": ("syag.cluster", "cluster"),
        "score_all": ("syag.cluster", "score_all"),
        "cohesion_score": ("syag.cluster", "cohesion_score"),
        "god_nodes": ("syag.analyze", "god_nodes"),
        "surprising_connections": ("syag.analyze", "surprising_connections"),
        "suggest_questions": ("syag.analyze", "suggest_questions"),
        "generate": ("syag.report", "generate"),
        "to_json": ("syag.export", "to_json"),
        "to_html": ("syag.export", "to_html"),
        "to_svg": ("syag.export", "to_svg"),
        "to_canvas": ("syag.export", "to_canvas"),
        "to_wiki": ("syag.wiki", "to_wiki"),
        "reflect": ("syag.reflect", "reflect"),
        "save_query_result": ("syag.ingest", "save_query_result"),
    }
    if name in _map:
        import importlib
        mod_name, attr = _map[name]
        mod = importlib.import_module(mod_name)
        return getattr(mod, attr)
    raise AttributeError(f"module 'syag' has no attribute {name!r}")
