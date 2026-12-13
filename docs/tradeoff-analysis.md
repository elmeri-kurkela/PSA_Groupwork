# Trade-off Analysis – Secondhand Comic Bookstore

Group 12

This document lists alternatives that were considered during the development process, along with their trade-offs.

## Technology choices

### Python vs Node.js

Python was chosen over Node.js because it fits the project's tech stack and architectural priorities more closely.
The backend is built on FastAPI, SQLAlchemy and the standard unittest library, which work together in Python
without any additional integration. Python suits the Clean Architecture approach chosen for this project:
abstract classes and dependency injection allow us to define repository interfaces in the inner layers and
implement them in the infrastructure layer. This supports the dependency rule without relying on heavy framework
machinery. In Node.js, achieving the same structure would need more external frameworks and libraries.

| Trade-off | Python disadvantage vs Node.js | Why it was accepted |
|---|---|---|
| Performance | Node.js's event-driven model handles large numbers of connections better. | The expected load of a single comic book shop's website is modest. |
| Dynamic typing | Type errors are not caught at compile time, unlike in TypeScript. | Type hints and FastAPI's runtime validation reduce the effect. |
| Testing framework limitations | unittest has limited parameterization and parallel-test support compared to some Node.js frameworks. | unittest requires no additional dependencies and is widely documented. |

### unittest vs pytest

unittest was chosen over pytest because it is built in, being part of Python's standard library.
It is widely documented and fits our approach of testing each layer in isolation with mocks.
unittest also supports Clean Architecture.

| Trade-off | unittest disadvantage vs pytest | Why it was accepted |
|---|---|---|
| Longer syntax | pytest uses plain functions and simple assert statements, making the code shorter. | The syntax is simple and does not take up much space in a small application. |
| Parameterization | pytest has built-in parameterized tests; unittest has only limited support. | unittest's `subTest` is enough to cover repeated test cases, since the project is small. |
| Parallel tests and plugins | Custom setup is needed to run unittest tests in parallel. pytest also has a large plugin ecosystem. | Test running time is not a concern, since the project is very small. |

### FastAPI vs Flask

FastAPI was chosen over Flask because it provides automatic OpenAPI documentation and request validation
without needing extensions. Its dependency injection system fits Clean Architecture.

| Trade-off | FastAPI disadvantage vs Flask | Why it was accepted |
|---|---|---|
| Learning curve | Flask is more minimal than FastAPI, which includes type hints, Pydantic models and dependency injection. | The features that FastAPI offers support Clean Architecture and improve the code. |
| Fewer built-in web features | Flask includes better tools for server-rendered pages and templates. | The application is only a backend, so these web features are not needed. |

### REST API vs GraphQL

A REST API was chosen over GraphQL mainly because it is required by the assignment. REST is also more suitable
for our backend, because the application does not have complex data relationships, and its operations are
straightforward CRUD operations.

| Trade-off | REST disadvantage vs GraphQL | Why it was accepted |
|---|---|---|
| No flexible queries | Different fields and resources cannot be combined into one custom query. | The backend gains little value from flexible queries, and there is only one type of client. |
| Multiple requests | Fetching related data can require several requests, e.g. genres and conditions. | There are very few relationships between data types. |
| Endpoint growth | Each new use case might need a new endpoint, while GraphQL uses a single endpoint with a schema. | The API is small, and FastAPI generates OpenAPI documentation automatically, making endpoints easy to maintain. |