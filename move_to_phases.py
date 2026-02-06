"""
Move all topic folders into 12 numbered phase folders.
Run from materials/ directory.
"""
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PHASE_FOLDERS = [
    "01-lam-quen",
    "02-kieu-du-lieu-co-ban",
    "03-dieu-khien-luong",
    "04-ham-va-cau-truc",
    "05-file-json-ngoai-le",
    "06-oop",
    "07-module-comprehension-decorator",
    "08-cong-cu-va-chat-luong-ma",
    "09-web-va-api",
    "10-du-lieu-va-phan-tich",
    "11-du-an-thuc-hanh",
    "12-chu-de-nang-cao",
]

# Phase 1-11: explicit mapping. Everything else goes to 12.
PHASE_TOPICS = {
    1: [
        "add-to-path", "basic-input-output-in-python", "bpython", "how-to-indent-in-python",
        "interacting-with-python", "ipython-console", "python-first", "python-first-steps",
        "python-print", "python-repl", "python-repl-314", "python-variables", "zen-of-python",
    ],
    2: [
        "formatting-floats-f-strings", "how-to-check-if-a-python-string-contains-a-substring",
        "how-to-remove-item-from-list-python", "iterate-through-dictionary-python",
        "python-array", "python-basic-data-types", "python-dicts", "python-f-string",
        "python-flatten-list", "python-format-mini-language", "python-formatted-output",
        "python-join-strings", "python-list", "python-lists-tuples", "python-set",
        "python-string", "python-string-formatting", "python-string-interpolation",
        "python-strip", "python-tuple", "replace-string-python", "sort-python-dictionary",
        "split-strings", "string-concatenation-python",
    ],
    3: [
        "python-break", "python-control-flow", "python-continue", "python-for-loop",
        "python-in-operator", "python-nested-loops", "python-range", "python-range-membership-test",
        "python-while-loop", "structural-pattern-matching",
    ],
    4: [
        "expressions-vs-statements", "name-main-idiom", "python-constants", "python-function",
        "python-optional-arguments", "python-scope-legb-rule", "python-script-structure",
        "python-use-global-variable-in-function",
    ],
    5: [
        "debug-python-errors", "flush-print", "loguru", "python-built-in-exceptions",
        "python-exceptions", "python-json", "python-logging", "python-multiple-exceptions",
        "python-raise-exception", "python-with-statement",
    ],
    6: [
        "duck-typing-python", "inheritance-and-composition", "instance-class-static-methods",
        "mvc-lego", "oop-in-java-vs-python", "python-class", "python-getter-setter",
        "python-magic-methods", "python-mixins", "python-oop", "python-property",
        "python-protocol", "solid-principles-python",
    ],
    7: [
        "functional-programming-python", "generators", "itertools-in-python3", "namespace-package",
        "primer-on-python-decorators", "python-closure", "python-dict-comprehension",
        "python-docstrings", "python-import", "python-init-py", "python-inner-functions",
        "python-list-comprehension", "python-namespace", "python-set-comprehension",
    ],
    8: [
        "document-your-python-project-with-mkdocs", "pep8-beautiful-code", "python-argparse",
        "python-click", "python-code-quality", "python-doctest", "python-pyproject-toml",
        "python-unittest", "readme-python-project", "typer-cli-python", "unittest-mock",
    ],
    9: [
        "build-a-rest-api-frontend", "consuming-apis-python", "create-django-project",
        "django-diary", "django-flashcards-app", "django-gunicorn-nginx", "django-hosting-heroku",
        "django-markdown", "django-migrations", "django-pagination", "django-todo-list",
        "django-user-management", "django-view-auth", "django-vue-graphql", "fastapi",
        "fastapi-jinja2-template", "fastapi-python-web-apis", "fastapi-url-shortener",
        "flask-connexion-rest-part-1", "flask-connexion-rest-part-2", "flask-connexion-rest-part-3",
        "flask-connexion-rest-part-4", "flask-database", "flask-google-login", "flask-logging",
        "flask-project", "primer-on-jinja-templating", "python-flask-example-heroku",
        "python-http-server", "python-requests", "python-web-applications", "serverless-sms-service",
    ],
    10: [
        "data-analysis", "duckdb", "folium-web-maps", "geopandas-basics", "histograms",
        "how-to-drop-null-values-in-pandas", "introduction-combining-data-pandas-merge-join-and-concat",
        "intro-to-bokeh", "jupyter-lab-files", "marimo-notebook", "narwhals-python",
        "numpy-examples", "numpy-random-normal", "numpy-reshape", "numpy-rng", "numpy-tutorial",
        "pandas-fast-flexible-intuitive", "pandas-gradebook-project", "pandas-groupby",
        "pandas-intro", "pandas-iterate-over-rows", "pandas-pivot-table", "pandas-reset-index",
        "polars-groupby", "polars-lazyframe", "polars-missing-data", "polars-vs-pandas",
        "power-bi-python", "practical-k-means", "python-dash", "python-polars", "random-data",
        "scipy-linalg", "seaborn-visualization", "sklearn-train-test-split", "storing-images",
    ],
    11: [
        "advent-of-code", "arcade-a-primer", "arcade-platformer", "asterioids-pygame-project",
        "build-a-blog-from-scratch-django", "build-a-django-content-aggregator", "build-a-web-scraper",
        "build-a-gui-with-wxpython", "build-python-turtle-game-space-invaders-clone",
        "bulk-file-rename-tool-python", "contact-book-python-textual", "directory-tree-generator-python",
        "game-of-life-python", "geoshops", "hangman-pysimplegui", "hangman-tui", "nearbyshops",
        "python-contact-book", "python-practice-problems", "python-quiz-application",
        "python-site-connectivity-checker", "python-tic-tac-toe-game-tkinter", "python-wordle",
        "pyqt-calculator-tutorial", "pygame-a-primer", "qt-designer-python", "rp-portfolio",
        "tic-tac-toe-ai-python", "top-python-game-engines", "weather-app", "web-scraping-bs4",
        "web-scraping-with-scrapy-and-mongodb", "python-web-scraping-practical-introduction", "wordcount",
    ],
}


def build_folder_to_phase():
    """Map each topic folder name to phase 1-12."""
    folder_to_phase = {}
    for phase, topics in PHASE_TOPICS.items():
        for name in topics:
            folder_to_phase[name] = phase
    return folder_to_phase


def main():
    folder_to_phase = build_folder_to_phase()
    skip = set(PHASE_FOLDERS) | {".cursor", ".devcontainer", ".github", ".git"}

    for name in os.listdir(ROOT):
        path = ROOT / name
        if not path.is_dir() or name in skip:
            continue
        phase = folder_to_phase.get(name, 12)
        dest_dir = ROOT / PHASE_FOLDERS[phase - 1]
        dest = dest_dir / name
        if dest.exists():
            print(f"Skip (dest exists): {name} -> {dest_dir.name}/")
            continue
        print(f"Move: {name} -> {dest_dir.name}/")
        shutil.move(str(path), str(dest))

    print("Done.")


if __name__ == "__main__":
    main()
