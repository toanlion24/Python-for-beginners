---
name: Hướng dẫn học tập repo
overview: Tạo một tài liệu hướng dẫn học tập (learning path) dựa trên toàn bộ repo Real Python materials, sắp xếp theo trình tự từ dễ đến khó, từ đầu đến cuối, theo các giai đoạn và chủ đề rõ ràng.
todos: []
isProject: false
---

# Hướng dẫn học tập từ dễ đến khó (từ đầu đến cuối)

## Bối cảnh repo

- **Nguồn:** [Real Python Materials](https://github.com/realpython/materials) — tài liệu và mã mẫu đi kèm các bài viết trên [realpython.com](https://realpython.com).
- **Cấu trúc:** Mỗi thư mục con tương ứng một bài/tutorial; trong thư mục có code mẫu và thường có `README.md` với link tới bài viết gốc.
- **Hiện trạng:** [README.md](d:\GITHUB\PythonBasic\materials\README.md) ở root chỉ nói về đóng góp và linting, **chưa có** lộ trình học hay chỉ mục theo độ khó.

## Mục tiêu (đã cập nhật)

- **Tạo 12 folder** có đánh số thứ tự (01 → 12) ngay dưới `materials/`.
- **Gom toàn bộ** các thư mục chủ đề (tutorial) hiện đang nằm ngang ở `materials/` vào đúng 1 trong 12 folder theo lộ trình từ dễ đến khó, từ đầu đến cuối.
- **Không** tạo thêm file hướng dẫn riêng (LEARNING_GUIDE.md) — cấu trúc folder đã thể hiện lộ trình; có thể thêm README ngắn trong từng folder đánh số để mô tả phase.

## 12 folder đánh số (tên đề xuất)

| Số  | Tên folder                          | Nội dung                                           |
| --- | ----------------------------------- | -------------------------------------------------- |
| 01  | `01-lam-quen`                       | Cài đặt, chạy Python, REPL, bước đầu               |
| 02  | `02-kieu-du-lieu-co-ban`            | str, list, tuple, dict, set, format chuỗi          |
| 03  | `03-dieu-khien-luong`               | if/else, for, while, range, break/continue         |
| 04  | `04-ham-va-cau-truc`                | Hàm, tham số, scope, script, main                  |
| 05  | `05-file-json-ngoai-le`             | with, file, JSON, try/except, logging              |
| 06  | `06-oop`                            | Class, kế thừa, property, magic methods            |
| 07  | `07-module-comprehension-decorator` | import, comprehension, itertools, decorators       |
| 08  | `08-cong-cu-va-chat-luong-ma`       | CLI, testing, format, doc                          |
| 09  | `09-web-va-api`                     | HTTP, Flask, FastAPI, Django                       |
| 10  | `10-du-lieu-va-phan-tich`           | NumPy, Pandas, Jupyter, visualization              |
| 11  | `11-du-an-thuc-hanh`                | Ứng dụng hoàn chỉnh (web, GUI, game, tool)         |
| 12  | `12-chu-de-nang-cao`                | Async, type hints, concurrency, AI/LLM, chuyên sâu |

**Lưu ý:** Có thể dùng tên tiếng Anh (ví dụ `01-getting-started`) nếu cần tránh ký tự Unicode trong đường dẫn.

## Cách triển khai

1. **Tạo 12 folder** trong `materials/`: `01-lam-quen`, `02-kieu-du-lieu-co-ban`, … `12-chu-de-nang-cao`.
2. **Tạo file ánh xạ** (ví dụ `materials/MAPPING.csv` hoặc `materials/scripts/move-topics.json`) liệt kê từng thư mục chủ đề → số phase (1–12). Danh sách đầy đủ ~290 thư mục cần được gán vào đúng phase (xem bảng gợi ý dưới).
3. **Di chuyển** từng thư mục chủ đề vào folder tương ứng (ví dụ: `materials/interacting-with-python` → `materials/01-lam-quen/interacting-with-python`). Thực hiện bằng script (PowerShell hoặc Python) đọc file ánh xạ để tránh sai sót.
4. **Không di chuyển** các thư mục đặc biệt: `.cursor`, `.devcontainer`, `.github`, và các file/folder khác không phải tutorial (ví dụ `requirements.txt`, `README.md` ở root).
5. **(Tùy chọn)** Thêm trong mỗi folder `01-…` đến `12-…` một file `README.md` ngắn mô tả phase và thứ tự học.

## Bảng ánh xạ gợi ý (phase → danh sách thư mục)

- **01:** add-to-path, basic-input-output-in-python, bpython, how-to-indent-in-python, interacting-with-python, ipython-console, python-first, python-first-steps, python-print, python-repl, python-repl-314, python-variables, zen-of-python
- **02:** formatting-floats-f-strings, how-to-check-if-a-python-string-contains-a-substring, how-to-remove-item-from-list-python, iterate-through-dictionary-python, python-array, python-basic-data-types, python-dicts, python-f-string, python-flatten-list, python-format-mini-language, python-formatted-output, python-join-strings, python-list, python-lists-tuples, python-set, python-string, python-string-formatting, python-string-interpolation, python-strip, python-tuple, replace-string-python, sort-python-dictionary, split-strings, string-concatenation-python
- **03:** python-break, python-control-flow, python-continue, python-for-loop, python-in-operator, python-nested-loops, python-range, python-range-membership-test, python-while-loop, structural-pattern-matching
- **04:** expressions-vs-statements, name-main-idiom, python-constants, python-function, python-optional-arguments, python-scope-legb-rule, python-script-structure, python-use-global-variable-in-function
- **05:** debug-python-errors, flush-print, loguru, python-built-in-exceptions, python-exceptions, python-json, python-logging, python-multiple-exceptions, python-raise-exception, python-with-statement
- **06:** duck-typing-python, inheritance-and-composition, instance-class-static-methods, mvc-lego, oop-in-java-vs-python, python-class, python-getter-setter, python-magic-methods, python-mixins, python-oop, python-property, python-protocol, solid-principles-python
- **07:** functional-programming-python, generators, itertools-in-python3, namespace-package, primer-on-python-decorators, python-closure, python-dict-comprehension, python-docstrings, python-import, python-init-py, python-inner-functions, python-list-comprehension, python-namespace, python-set-comprehension
- **08:** document-your-python-project-with-mkdocs, pep8-beautiful-code, python-argparse, python-click, python-code-quality, python-doctest, python-pyproject-toml, python-unittest, readme-python-project, typer-cli-python, unittest-mock
- **09:** build-a-rest-api-frontend, consuming-apis-python, create-django-project, django-diary, django-flashcards-app, django-gunicorn-nginx, django-hosting-heroku, django-markdown, django-migrations, django-pagination, django-todo-list, django-user-management, django-view-auth, django-vue-graphql, fastapi, fastapi-jinja2-template, fastapi-python-web-apis, fastapi-url-shortener, flask-connexion-rest-part-1, flask-connexion-rest-part-2, flask-connexion-rest-part-3, flask-connexion-rest-part-4, flask-database, flask-google-login, flask-logging, flask-project, primer-on-jinja-templating, python-flask-example-heroku, python-http-server, python-requests, python-web-applications, serverless-sms-service
- **10:** data-analysis, duckdb, folium-web-maps, geopandas-basics, histograms, how-to-drop-null-values-in-pandas, introduction-combining-data-pandas-merge-join-and-concat, intro-to-bokeh, jupyter-lab-files, marimo-notebook, narwhals-python, numpy-examples, numpy-random-normal, numpy-reshape, numpy-rng, numpy-tutorial, pandas-fast-flexible-intuitive, pandas-gradebook-project, pandas-groupby, pandas-intro, pandas-iterate-over-rows, pandas-pivot-table, pandas-reset-index, polars-groupby, polars-lazyframe, polars-missing-data, polars-vs-pandas, power-bi-python, practical-k-means, python-dash, python-polars, random-data, scipy-linalg, seaborn-visualization, sklearn-train-test-split, storing-images
- **11:** advent-of-code, arcade-a-primer, arcade-platformer, asterioids-pygame-project, build-a-blog-from-scratch-django, build-a-django-content-aggregator, build-a-web-scraper, build-a-gui-with-wxpython, build-python-turtle-game-space-invaders-clone, bulk-file-rename-tool-python, contact-book-python-textual, directory-tree-generator-python, game-of-life-python, geoshops, hangman-pysimplegui, hangman-tui, nearbyshops, python-contact-book, python-practice-problems, python-quiz-application, python-site-connectivity-checker, python-tic-tac-toe-game-tkinter, python-wordle, pyqt-calculator-tutorial, pygame-a-primer, qt-designer-python, rp-portfolio, tic-tac-toe-ai-python, top-python-game-engines, weather-app, web-scraping-bs4, web-scraping-with-scrapy-and-mongodb, python-web-scraping-practical-introduction, wordcount
- **12:** Tất cả các thư mục còn lại chưa được liệt kê ở 01–11 (async, type hints, concurrency, AI/LLM, cấu trúc dữ liệu nâng cao, Python version-specific, bindings, v.v.). Cần rà soát danh sách đầy đủ từ `Get-ChildItem` và gán hết vào 12, không bỏ sót.

## Lưu ý khi di chuyển

- **Git:** Sau khi move, cần `git add` / `git rm` (hoặc `git mv`) để Git nhận di chuyển; nên dùng `git mv` hoặc move rồi `git add` để giữ history nếu có thể.
- **Đường dẫn tương đối:** Một số script trong từng tutorial có thể tham chiếu lẫn nhau hoặc đến root; sau khi move, đường dẫn tương đối thay đổi — kiểm tra lại các script quan trọng nếu cần.
- **CI/README:** Nếu có workflow hoặc link trong README root trỏ trực tiếp tới đường dẫn con (ví dụ `materials/python-print`), cần cập nhật thành `materials/01-lam-quen/python-print`.

## Deliverable

- 12 folder đánh số: `01-lam-quen` … `12-chu-de-nang-cao` trong `materials/`.
- Toàn bộ thư mục chủ đề (tutorial) được **di chuyển** vào đúng 1 trong 12 folder; không còn thư mục tutorial nằm ngang ở root `materials/`.
- Một file ánh xạ hoặc script tái tạo được (ví dụ `MAPPING.csv` hoặc script Python/PowerShell đọc cấu trúc) để sau này có thể kiểm tra hoặc sửa lại.
- (Tùy chọn) README ngắn trong mỗi folder 01–12; (tùy chọn) một dòng trong README root trỏ tới cấu trúc 12 folder.

---

## Đánh số thứ tự học trong từng folder (01–12)

### Mục tiêu

Trong **mỗi** folder phase (`01-lam-quen` … `12-chu-de-nang-cao`), đánh số thứ tự học từ đầu đến cuối bằng cách **đổi tên** mỗi thư mục chủ đề thành dạng `NN-tên-gốc` (NN = 01, 02, …). Ví dụ:

- `01-lam-quen/` chứa: `01-interacting-with-python`, `02-python-first-steps`, `03-basic-input-output-in-python`, … `13-zen-of-python`
- `02-kieu-du-lieu-co-ban/` chứa: `01-python-basic-data-types`, `02-python-string`, … `24-string-concatenation-python`
- Tương tự cho 03 … 12.

Như vậy khi mở bất kỳ phase nào, thứ tự học đã rõ theo số thứ tự.

### Quy tắc đánh số

- **Định dạng:** `NN-tên-thư-mục-gốc` với NN là số thứ tự zero-padded:
  - Nếu phase có **&lt; 100** chủ đề: 2 chữ số (`01`, `02`, …, `99`).
  - Nếu phase có **≥ 100** chủ đề (ví dụ phase 12): 3 chữ số (`001`, `002`, …).
- **Thứ tự học:**
  - Phase 1–11: dùng đúng thứ tự trong bảng ánh xạ ở trên (mục đầu = 01, mục thứ hai = 02, …).
  - Phase 12: thứ tự alphabet theo tên thư mục (để ổn định và dễ tra cứu), hoặc có thể định nghĩa danh sách thứ tự riêng nếu cần.

### Cách triển khai

1. **Script Python** (ví dụ `materials/number_order_in_phases.py`):

- Dùng lại `PHASE_TOPICS` từ `move_to_phases.py` cho phase 1–11 để có danh sách tên thư mục **theo thứ tự**.
- Phase 12: đọc tên tất cả thư mục con hiện có trong `12-chu-de-nang-cao`, sắp xếp alphabet.
- Với mỗi phase folder:
  - Với mỗi thư mục con (theo thứ tự đã định), đổi tên thành `NN-tên-gốc`.
  - Tránh conflict khi đổi tên: dùng bước trung gian (đổi sang tên tạm `__NN__` rồi mới đổi sang `NN-tên-gốc`) hoặc đổi từ số lớn đến số nhỏ (tránh ghi đè).

1. **Không đổi tên** nếu thư mục đã có prefix dạng `NN-` (để script chạy lại an toàn hoặc bỏ qua lần đầu).
2. Chạy script từ thư mục `materials/`.

### Lưu ý

- Git: dùng `git mv` hoặc sau khi đổi tên chạy `git add` để Git nhận rename.
- Một số link nội bộ hoặc CI có thể tham chiếu đường dẫn cũ; sau khi đổi tên cần cập nhật nếu có.

### Deliverable (phần đánh số)

- Tất cả thư mục chủ đề **bên trong** từng folder `01-lam-quen` … `12-chu-de-nang-cao` có dạng `01-...`, `02-...`, … (hoặc `001-...` cho phase có ≥100 mục).
- Script `number_order_in_phases.py` (hoặc tương đương) để tái tạo/kiểm tra thứ tự.
