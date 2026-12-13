# Trade-off Analysis – Secondhand Comic Bookstore

Group 12

This document summarises the main decisions we made, the alternatives we considered and the trade-offs we accepted.
Our guiding principle was: keep the system simple enough for one small bookstore, but structured so that it is easy
to test, change and extend.

## 1. Architectural decisions

| Decision | Alternative considered | Cost we accepted | Why we accepted it |
|---|---|---|---|
| **Clean Architecture** in each module (API, Application, Domain, Infrastructure; dependencies point inward) | Simple layered / MVC structure where routes use database models directly | More files and mapping code: a comic is described three times (`ComicModel`, `Comic`, `ComicResponse`) | Business rules are independent of FastAPI and SQLAlchemy, use cases are unit tested with mocks, and the team built layers in parallel against agreed contracts |
| **Modular monolith**: one FastAPI app with Comic Catalogue and Ordering modules | Microservices with separate deployments and databases | Modules cannot be deployed or scaled separately | Avoids network calls, distributed transactions and extra deployment work that one bookstore does not need; module boundaries keep a later split possible |
| **Modules talk through a port**: Ordering defines `ComicAvailability`; Catalogue implements it. No foreign key from `order_items.comic_id` to `comics` | Ordering imports the Catalogue repository directly; a foreign key links the tables | The database does not guarantee that a referenced comic exists; the adapter checks it when reserving | Ordering depends only on an interface it owns (Dependency Inversion), so the modules stay independent in code and in the database |
| **Exceptions** mapped to HTTP codes in each module's `error_handlers.py` | Result objects returned by use cases | Possible errors are not visible in function signatures | Idiomatic in Python and FastAPI, shorter code, routes contain no error handling, and all HTTP mapping is in one place |
| **Pessimistic locking** (`SELECT ... FOR UPDATE`) in the order transaction | Optimistic locking with a version column, or no locking | Concurrent orders for the same comic wait for each other | A comic can never be sold twice; the wait is negligible for a small shop, and no retry logic is needed |

### Architectural style: why Clean Architecture

We compared three styles before starting. The table shows how they would affect this project.

| Criterion | Traditional layered / MVC | Clean Architecture (chosen) | Microservices |
|---|---|---|---|
| What business rules depend on | The web framework and the database models | Nothing: the domain has no framework imports | Each service's own stack |
| Testing a use case without a database | Hard: logic is mixed with database code | Easy: replace the repository port with a mock | Easy inside a service, hard end to end |
| Amount of code | Least | More: ports, adapters and mappers | Most: APIs and clients between services |
| Deployment and operations | One application | One application | Many services, network calls, monitoring |
| Effect of changing the database | Business code changes too | Only the infrastructure layer changes | Changes per service |
| Fit for one small bookstore | Fast to build, but harder to change later | Good balance of structure and simplicity | Too complex for the scale |

Layered/MVC would have been faster to start, but every change to the database or framework would reach the
business rules. Microservices would give independent deployment, which one bookstore does not need, at a high
operational cost. Clean Architecture costs more code, but it keeps the business rules independent and testable,
and with the modular-monolith structure it still leaves the option to split the modules later.


## 2. Technology choices

| Chosen | Alternative | Main disadvantage of our choice | Why we accepted it |
|---|---|---|---|
| **Python** | Node.js | Fewer concurrent connections than Node's event loop; type errors are not caught at compile time | The load of one shop is modest; type hints and FastAPI's runtime validation reduce typing errors |
| **FastAPI** | Flask | Steeper learning curve (type hints, Pydantic, dependency injection) | Built-in OpenAPI/Swagger, request validation and dependency injection support Clean Architecture |
| **unittest** | pytest | Longer syntax and limited parameterisation and parallel runs | Part of the standard library; `subTest` covers repeated cases; test run time is not a concern in a small project |
| **REST API** | GraphQL | No flexible queries; related data may need several requests | Required by the assignment; the data has few relationships and there is one type of client |
| **PostgreSQL + SQLAlchemy + Alembic** | SQLite, or raw SQL without an ORM | Needs a database server (Docker) and an extra mapping layer | ACID transactions and row locking make ordering reliable; Alembic versions the schema |

## 3. Summary

Most of our trade-offs choose clarity and reliability over performance and flexibility. This fits the scale of the
application: a single bookstore with modest traffic, where selling a comic twice or tangled code would cost more than
a few extra files. Module-level decisions for the catalogue are documented in [comic-catalogue.md](comic-catalogue.md).