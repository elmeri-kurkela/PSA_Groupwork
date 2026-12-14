# AI usage during groupwork

Usage of AI during groupwork is documented here.

## In documentation

1. AI was used to come up with a structure for the Software Architecture Description.
   - Claude Sonnet 5.5 was provided with the assignment and evaluation criteria, along with
     the prompt: "What should be in a Software Architecture Description?".
   - The parts that we thought that were relevant were implemented into the document as headings.
   - AI was used here, because it was difficult resources for a template online, and every resource
     seemed to do something differently. Many online resources also provided documentation templates
     that were meant for much bigger projects.

2. Comic Catalogue documentation and trade-off analysis--lili 
   - Tool: Claude Opus 5.5 in Claude Code.
   - Claude drafted `docs/comic-catalogue.md` (layer diagram, sequence diagram, ER diagram and design
     decisions in Mermaid), the "Architectural decisions" section and the architectural style comparison in
     `docs/tradeoff-analysis.md`, and the condensed version of the trade-off analysis.
   - Claude also compared the SAD with the code and pointed out mismatches (for example, Genre and Condition
     are enums, not tables).
   - Verification: I checked every diagram against the code and the Alembic migrations, rendered the
     diagrams in mermaid.live and on GitHub, and converting his trade-off PDF to Markdown.
     One sequence diagram step was corrected after review (the use case does not call the error handler directly).

## In programming

1. Generative AI (GPT-6) was used to help implement the ordering module, including order placement, retrieval and cancellation, validation and error handling, and persistence. The team reviewed and integrated the generated code into the application.

2. AI was used to help implementing the API layer according to the Software Architecture Description.

- Claude Sonnet 5.5 was provided with the documentation along with the prompt "How should I start creating the API layer?".
- The AI proposed the creation of the files dependencies.py, error_handlers.py, routes.py and schemas.py in api/ of both modules.
- The files were created one by one, and AI was further used to clarify the function of these files with prompts such as "What should be in schemas.py?", when needed. This further clarification was used as help to write the code into the files.

3. AI was used to fix a dependency rule violation in the API layer, where the file dependencies.py under both ordering/api and comic_catalogue/api imported classes from the Infrastructure layer.

- Claude Sonnet 5.5 was provided with the dependencies.py files, the project structure and the evaluation criteria, along with a prompt: "Does the dependencies file break the dependency rule?" and "Is there a way to fix this?"
- The AI proposed a fix where the dependencies.py files would only have declarations and that the wiring would be moved to main.py. The AI provided code that was reviewed and the application was then tested to be functional.

Comic Catalogue module--lili chen

- Tool: Claude Opus 5.5 in Claude Code, used as a tutor.
- Claude explained the Clean Architecture concepts and proposed code for the `Comic` validation rules,
  the `ComicRepository` port, `SqlAlchemyComicRepository`, the use cases (`ListComics`, `GetComic`,
  `ListGenres`, `ListConditions`), the dependency wiring in `api/dependencies.py` and the seed data migration.
- I typed the code myself, ran every step and committed it. Claude reviewed my terminal output and screenshots.
- Claude also helped to debug setup problems (missing `DATABASE_URL`, a wrong database user name, a missing
  `db.close()` call) and to resolve merge conflicts.
- Verification: each step was tested in the terminal or in Swagger (for example, `GET /comics` with filters,
  and 404 for a missing comic). The unit and integration tests were written separately by Nimesha.

## Other

1. AI was used to create a "checklist" from the assignment's evaluation criteria.

- This was done during the end of the development process as a part of finishing touches.
- Claude Sonnet 5.5 was provided with the assignment and evaluation criteria, along with
  the prompt: "Create a checklist for the application based on the evaluation criteria".
- The provided output was used to assist filling out the self evaluation document and to prepare for the presentation.
- AI was used here, because the team members each had their own responsibilities in both architectural design and
  programming and work was often done independent of other members. There was a risk that some requirements would not be
  completed by anyone, if there was a miscommunication, for example.

2. Git workflow and progress checks--lili chen
   - Claude Opus 5.5 explained the Git workflow (feature branches, pull requests, merge commits instead of
     squash, `git pull --ff-only`) and compared the repository with the assignment's grading criteria.
   - This was used to find missing parts before the presentation, for example the missing architectural
     decisions in the trade-off analysis and the empty AI-USE.md sections.