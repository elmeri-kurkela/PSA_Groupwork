# Presentation Guide – Secondhand Comic Bookstore (Group 12)

This page collects everything we show at the review on **15 December 2026**.
Each row maps one assessment criterion to the place in the repository that demonstrates it.
Click a link to jump straight to the file, section or line range.

> Line links point to the `main` branch. If code changes, the line numbers may shift slightly.

---

## 0. Required deliverables (checklist)

| Requirement | Where |
|---|---|
| Source code in GitHub | [`src/`](../src) |
| README (overview, install, setup, run, API access) | [README.md](../README.md) |
| System Architecture Description | [System-Architecture-Description.pdf](System-Architecture-Description.pdf) |
| Component / layer diagram | [Components-Diagram.png](diagrams/Components-Diagram.png), [Comic Catalogue layer diagram](comic-catalogue.md#2-layers) |
| Trade-off analysis (1–2 pages) | [tradeoff-analysis.md](tradeoff-analysis.md) |
| Swagger / OpenAPI | `http://127.0.0.1:8000/docs` (see [Live demo](#1-live-demo-swagger)) |
| AI use documentation | [AI-USE.md](AI-USE.md) |
| Testing documentation | [testing.md](testing.md) |

---

## 1. Live demo (Swagger)

Start the system (details in [README §5–8](../README.md#5-start-the-postgresql-database)):

```powershell
docker compose up -d
```

```powershell
alembic upgrade head
```

```powershell
uvicorn main:app --reload --app-dir src
```

Open **http://127.0.0.1:8000/docs** and run the requests in this order:

| # | Request | What it shows | Expected |
|---|---|---|---|
| 1 | `GET /api/v1/health` | App and database are connected | 200 |
| 2 | `GET /api/v1/genres`, `GET /api/v1/conditions` | Value objects exposed as lists | 200 |
| 3 | `GET /api/v1/comics?genre=Superhero` | Filtering with query parameters | 200 |
| 4 | `GET /api/v1/comics?q=batman` | Title search (case-insensitive) | 200 |
| 5 | `GET /api/v1/comics/9999` | Domain error mapped to HTTP | 404 |
| 6 | `POST /api/v1/orders` with `{"comic_ids": [1, 2]}` | Order created, `Location` header set | 201 |
| 7 | `GET /api/v1/comics/1` | Ordered comic is now `is_available: false` | 200 |
| 8 | `POST /api/v1/orders` with `{"comic_ids": [1]}` again | Comic already sold | 409 |
| 9 | `POST /api/v1/orders` with `{"comic_ids": []}` | Empty order rejected | 422 |
| 10 | `GET /api/v1/orders/{id}` (id from step 6) | Order with item snapshots | 200 |
| 11 | `DELETE /api/v1/orders/{id}` | Order cancelled, comics released | 204 |
| 12 | `GET /api/v1/comics/1` | Comic is available again | 200 |

The seed data has 10 comics; *The Amazing Spider-Man #300* is seeded as sold
([seed migration](../alembic/versions/3ec4e5e3b766_seed_comics.py#L109-L115)).

---

## A. Clean Architecture (8 p)

| Criterion | Show this | Talking point |
|---|---|---|
| Dependency rule (2) | [SAD §4.3](System-Architecture-Description.pdf) (page 4), [Comic Catalogue layer diagram](comic-catalogue.md#2-layers) | Imports point inward. The domain imports nothing from FastAPI or SQLAlchemy. |
| Project structure (2) | [`src/comic_catalogue/`](../src/comic_catalogue), [`src/ordering/`](../src/ordering) | Each module has `api/`, `application/`, `domain/`, `infrastructure/`. |
| Use cases and error handling (2) | [GetComic](../src/comic_catalogue/application/get_comic.py#L8-L15), [PlaceOrder](../src/ordering/application/place_order.py#L10-L31), [domain errors](../src/ordering/domain/errors.py) | One class per use case. Domain exceptions are the "equivalent technique" to result types. |
| Interface adapters, no business logic (1) | [catalogue routes](../src/comic_catalogue/api/routes.py#L22-L54), [ordering routes](../src/ordering/api/routes.py#L13-L64), [error handlers](../src/ordering/api/error_handlers.py#L18-L54), [schemas](../src/ordering/api/schemas.py) | Routes only call `use_case.execute(...)`. Error handlers turn domain errors into 404/409/422. |
| Frameworks and drivers isolated (1) | [SqlAlchemyComicRepository](../src/comic_catalogue/infrastructure/persistence/repositories/comic_repository.py#L13-L59), [database session](../src/shared/database/database.py), [app setup in main.py](../src/main.py#L44-L75) | The `domain/` and `application/` layers import neither FastAPI nor SQLAlchemy. Frameworks stay in `api/`, `infrastructure/`, `shared/` and `main.py`. |

---

## B. Architecture quality and design principles (8 p)

| Criterion | Show this | Talking point |
|---|---|---|
| Two SOLID principles (2) | **SRP:** [ListComics](../src/comic_catalogue/application/list_comics.py), [GetComic](../src/comic_catalogue/application/get_comic.py) – one use case per class.<br>**DIP:** [ComicRepository port](../src/comic_catalogue/domain/repositories/comic_repository.py#L8-L21) implemented by [SqlAlchemyComicRepository](../src/comic_catalogue/infrastructure/persistence/repositories/comic_repository.py#L13).<br>**ISP:** [ComicAvailability](../src/ordering/application/ports/comic_availability.py#L15-L30) exposes only the two operations Ordering needs. | High-level code depends on abstractions, not on SQLAlchemy. |
| Dependency Injection (1) | [composition root in main.py](../src/main.py#L78-L132), [catalogue declarations](../src/comic_catalogue/api/dependencies.py#L14-L31), [ordering declarations](../src/ordering/api/dependencies.py#L11-L23) | The API layer only declares which use case it needs. `main.py` builds the repositories and use cases and connects them, so the API layer never imports infrastructure. |
| Maintainability and extension (3) | [Trade-off analysis §1](tradeoff-analysis.md#1-architectural-decisions), [Unit of Work port](../src/ordering/application/ports/unit_of_work.py#L10-L35) | Modules talk through ports, not foreign keys or imports of each other's models. A new database or a new module needs no change to use cases. |
| Static typing (2) | [Comic entity](../src/comic_catalogue/domain/entities/comic.py#L17-L27), [ComicRepository](../src/comic_catalogue/domain/repositories/comic_repository.py#L11-L21), [Order entity](../src/ordering/domain/entities/order.py#L10-L33) | Type hints on entities, ports, use cases and schemas. |

---

## C. Domain-based design (2 p)

| Criterion | Show this | Talking point |
|---|---|---|
| Domain names (1) | [Comic](../src/comic_catalogue/domain/entities/comic.py#L37-L48) (`mark_as_sold`, `mark_as_available`), [Order / OrderItem](../src/ordering/domain/entities/order.py#L10-L33), `PlaceOrder`, `CancelOrder` | Names use the bookstore's language. |
| Entities and values (1) | **Entities:** [Comic](../src/comic_catalogue/domain/entities/comic.py#L17-L87), [Order](../src/ordering/domain/entities/order.py#L18-L33).<br>**Value objects:** [Genre](../src/comic_catalogue/domain/value_objects/genre.py), [Condition](../src/comic_catalogue/domain/value_objects/condition.py), [OrderItem](../src/ordering/domain/entities/order.py#L10-L15) | The Comic entity validates itself (title, price, decimals) in `__post_init__`. |

---

## D. Interfaces and integrations (4 p)

| Criterion | Show this | Talking point |
|---|---|---|
| RESTful API (2) | [Comic Catalogue endpoints](comic-catalogue.md#5-api-endpoints), [SAD §7](System-Architecture-Description.pdf) (pages 5–6), [POST returns 201 + Location](../src/ordering/api/routes.py#L13-L35), [DELETE returns 204](../src/ordering/api/routes.py#L51-L64) | Plural nouns, `/api/v1` versioning, query parameters for filtering, correct status codes. |
| Swagger / OpenAPI (2) | `http://127.0.0.1:8000/docs` – see [Live demo](#1-live-demo-swagger) | Generated by FastAPI from type hints and Pydantic schemas. |

---

## E. Documentation and trade-off analysis (9 p)

| Criterion | Show this |
|---|---|
| Layer / component diagram + two other diagrams (3) | 1. [Components diagram](diagrams/Components-Diagram.png) (also SAD §5)<br>2. [Comic Catalogue layer diagram](comic-catalogue.md#2-layers)<br>3. [PlaceOrder sequence diagram](diagrams/PlaceOrder-Sequence-Diagram.png) (also SAD §9.1)<br>4. [GetComic sequence diagram](comic-catalogue.md#3-request-flow-get-apiv1comicscomic_id)<br>5. [ER diagram](comic-catalogue.md#7-data-model) |
| Main architectural decisions, justified (3) | [Trade-off analysis §1](tradeoff-analysis.md#1-architectural-decisions), [Comic Catalogue design decisions](comic-catalogue.md#6-design-decisions-and-trade-offs), [SAD §2–3](System-Architecture-Description.pdf) (pages 1–2) |
| Alternatives and trade-offs (1) | [Layered/MVC vs Clean Architecture vs microservices](tradeoff-analysis.md#architectural-style-why-clean-architecture), [Technology choices](tradeoff-analysis.md#2-technology-choices) |
| Benefits and drawbacks of Clean Architecture (2) | [Architectural style comparison](tradeoff-analysis.md#architectural-style-why-clean-architecture), [Summary](tradeoff-analysis.md#3-summary) |

---

## F. Testing and QA (3 p)

| Criterion | Show this | Talking point |
|---|---|---|
| Unit and integration tests (1) | **Unit:** [test_get_comic.py](../tests/test_get_comic.py), [test_place_order.py](../tests/test_place_order.py), [test_cancel_order.py](../tests/test_cancel_order.py).<br>**API integration:** [test_catalogue_api.py](../tests/test_catalogue_api.py), [test_ordering_api.py](../tests/test_ordering_api.py) | 24 tests. Overview in [testing.md](testing.md). |
| Tests follow Clean Architecture (2) | [Mock(spec=ComicRepository)](../tests/test_get_comic.py#L14-L18), [ordering API test with mocked use cases](../tests/test_ordering_api.py#L24-L48) | Each layer is tested in isolation: use cases with mocked ports, routes with mocked use cases. |

Run the tests live:

```powershell
$env:PYTHONPATH="src"; $env:DATABASE_URL="sqlite://"; python -m unittest discover -s tests -v
```

---

## Team process

| Item | Where |
|---|---|
| Git history and pull requests | [Commits](https://github.com/elmeri-kurkela/PSA_Groupwork/commits/main), [Pull requests](https://github.com/elmeri-kurkela/PSA_Groupwork/pulls?q=is%3Apr) |
| Git workflow rules | [README – Git Workflow](../README.md#git-workflow) |
| AI use | [AI-USE.md](AI-USE.md) |
| Use case and error contracts | [contracts.md](contracts.md) |
