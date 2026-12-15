# Comic Catalogue Module

## 1. Purpose

The Comic Catalogue module stores, retrieves and lists comic book information:
title, genre, condition, description, price and availability.
It exposes a read-only HTTP API for browsing the catalogue.
A comic becomes unavailable when it is ordered; this change is made through
the Ordering module, not through the catalogue API.

## 2. Layers

The module follows Clean Architecture. Dependencies point inward only:
API → Application → Domain ← Infrastructure.

| Layer | Files | Responsibility |
|---|---|---|
| Domain | `domain/entities/comic.py`, `domain/value_objects/`, `domain/repositories/comic_repository.py`, `domain/errors.py` | Business rules, the `ComicRepository` port, domain errors. No framework imports. |
| Application | `application/list_comics.py`, `get_comic.py`, `list_genres.py`, `list_conditions.py` | One use case per class with an `execute` method. Depends only on the domain. |
| Infrastructure | `infrastructure/persistence/models/comic_model.py`, `infrastructure/persistence/repositories/comic_repository.py` | SQLAlchemy model and the repository adapter that implements the port. |
| API | `api/routes.py`, `api/schemas.py`, `api/dependencies.py`, `api/error_handlers.py` | HTTP routes, response schemas, declarations of the use cases that routes need, error → HTTP mapping. No infrastructure imports. |
| Composition root (outside the layers) | `src/main.py` | Creates the app and connects each declared use case to its real implementation. The only file that knows the concrete infrastructure classes of both modules. |

```mermaid
flowchart TB
    main["main.py<br/>(composition root)"]
    subgraph API["API layer"]
        routes["routes.py"]
        deps["dependencies.py<br/>(declarations)"]
        handlers["error_handlers.py"]
    end
    subgraph APP["Application layer"]
        usecases["ListComics / GetComic<br/>ListGenres / ListConditions"]
    end
    subgraph DOMAIN["Domain layer"]
        entity["Comic entity"]
        values["Genre / Condition enums"]
        port["ComicRepository (port)"]
        errors["Domain errors"]
    end
    subgraph INFRA["Infrastructure layer"]
        repo["SqlAlchemyComicRepository"]
        model["ComicModel"]
    end

    main --> API
    main --> usecases
    main --> repo
    routes --> deps
    deps --> usecases
    usecases --> port
    usecases --> entity
    usecases --> errors
    entity --> values
    repo -. implements .-> port
    repo --> model
    repo --> entity
    handlers --> errors
```

## 3. Request flow: `GET /api/v1/comics/{comic_id}`

```mermaid
sequenceDiagram
    autonumber
    participant Client
    participant Route as routes.py
    participant UseCase as GetComic
    participant Repo as SqlAlchemyComicRepository
    participant DB as PostgreSQL
    participant Handler as error_handlers.py

    Client->>Route: GET /api/v1/comics/5
    Route->>UseCase: execute(5)
    UseCase->>Repo: get_by_id(5)
    Repo->>DB: SELECT ... FROM comics WHERE id = 5
    alt comic exists
        DB-->>Repo: row
        Repo-->>UseCase: Comic (mapped from ComicModel)
        UseCase-->>Route: Comic
        Route-->>Client: 200 ComicResponse
    else comic does not exist
        DB-->>Repo: no row
        Repo-->>UseCase: None
        UseCase--xRoute: raise ComicNotFoundError
        Note over Route,Handler: FastAPI catches the error and calls the registered handler
        Handler-->>Client: 404 {"detail": "Comic not found"}
    end
```

## 4. Domain rules

The `Comic` entity validates itself in `__post_init__` and raises `InvalidComicError`:

- `id` is `None` (not saved yet) or a positive integer.
- `title` is not empty and at most 255 characters.
- `genre` is a `Genre` and `condition` is a `Condition`.
- `price` is a finite `Decimal`, greater than 0, at most 99999999.99, with at most 2 decimal places.
- `is_available` is a boolean.

Availability rules:

- `mark_as_sold()` raises `ComicUnavailableError` if the comic is already sold.
- `mark_as_available()` raises `ComicAlreadyAvailableError` if the comic is already available.

## 5. API endpoints

| Method | Path | Query parameters | Result |
|---|---|---|---|
| GET | `/api/v1/comics` | `genre`, `condition`, `is_available`, `q` (title search, case-insensitive) | 200, list of comics ordered by id |
| GET | `/api/v1/comics/{comic_id}` | – | 200, or 404 if not found |
| GET | `/api/v1/genres` | – | 200, all genre values |
| GET | `/api/v1/conditions` | – | 200, all condition values, best to worst |

## 6. Design decisions and trade-offs

**Repository port in the domain (Dependency Inversion).**
Use cases depend on the abstract `ComicRepository`, not on SQLAlchemy.
Benefit: use cases can be unit tested with an in-memory fake, and the database can change without touching business code.
Cost: more files and a mapping step for a simple read.

**Mapping `ComicModel` to `Comic`.**
The repository converts every database row into a domain entity.
Benefit: ORM objects never leak into the application or API layers, and data loaded from the database is validated by the domain rules.
Cost: the fields are defined twice (model and entity) and must be kept in sync.

**Genre and Condition as enums, not tables.**
Benefit: type-safe values, Swagger shows them as dropdowns, no joins.
Cost: adding a new genre needs a code change and a new deployment.
We accept this because the condition scale is a fixed comic grading standard and genres change rarely.

**"Not found" is decided by the use case.**
`get_by_id` returns `None`; `GetComic` raises `ComicNotFoundError`; the API maps it to 404.
Each layer has one job: the repository reads data, the use case applies the business decision, the API speaks HTTP.

**No create, update or delete endpoints.**
The assignment scope is browsing and ordering. Catalogue data is loaded by the seed migration.
Availability changes only through ordering.

**Seed data in an Alembic migration.**
Benefit: `alembic upgrade head` gives every developer the same demo data in one step, and it can be undone with `alembic downgrade`.
Cost: demo data is mixed with schema history; a production system would load data separately.

**Availability update from Ordering.**
`SqlAlchemyComicAvailability` (used by Ordering) locks the comic row with `SELECT ... FOR UPDATE` and sets `is_available` directly in the same transaction as the order.
Benefit: two customers cannot buy the same comic at the same time.
Cost: this path does not call `Comic.mark_as_sold()`, so the availability rule exists in two places.

## 7. Data model

Genre and condition are stored as text columns (enum values), not as separate tables.

```mermaid
erDiagram
    COMICS {
        int id PK
        varchar title "max 255"
        varchar genre "Genre enum value"
        varchar condition "Condition enum value"
        text description
        numeric price "10,2"
        boolean is_available "default true"
    }
    ORDERS {
        uuid id PK
    }
    ORDER_ITEMS {
        uuid order_id PK, FK
        int comic_id PK
        varchar title "copied from comic"
    }

    ORDERS ||--|{ ORDER_ITEMS : contains
    COMICS ||..o{ ORDER_ITEMS : "referenced by comic_id"
```

- `order_items.order_id` has a foreign key to `orders.id` with `ON DELETE CASCADE`.
- `order_items.comic_id` refers to a comic but has **no database foreign key**. The two modules stay
  independent at the database level; the Ordering use case checks that the comic exists.
- `order_items.title` is a copy of the comic title at order time, so the order still shows the title
  without reading the Catalogue tables.
- The schema allows many order items per comic, but the business rules allow at most one at a time:
  placing an order marks the comic as unavailable, and cancelling deletes the order and its items.