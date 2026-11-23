# PSA_Groupwork

# Second-Hand Comic Bookstore Management Backend

A RESTful backend application for managing a second-hand comic bookstore.

## 1. Git Workflow

The team uses a shared GitHub repository.

The `main` branch is used for the integrated project. For individual development tasks, create a separate branch.

First, make sure your local main branch is up to date:

```bash
git switch main
git pull origin main
```

Create a branch for your task:

```bash
git switch -c feature/your-feature-name
```

Examples:

```bash
git switch -c feature/customer-management
git switch -c feature/inventory-management
git switch -c feature/order-management
```

After completing and testing a small piece of work:

```bash
git add .
git commit -m "feat: describe your change"
git push -u origin feature/your-feature-name
```

Then create a Pull Request on GitHub to merge your changes into `main`.

**Important Git rules:**

- Do not commit your `.venv` directory.
- Do not commit your `.env` file or passwords.
- Do not work directly on `main` for individual features.
- Commit small, completed changes regularly.
- Pull the latest changes before starting new work.

## 2. Team Development

All team members should use the same repository and shared dependency configuration.

Before starting development, make sure you have:

1. Cloned the latest repository.
2. Created and activated your own `.venv`.
3. Installed dependencies from `requirements.txt`.
4. Created your own feature branch.

For questions or issues, contact the team and describe the command you ran and the error message you received.
