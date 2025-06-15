# Contributing to Temperature & Energy Consumption in Germany

🎉 First off, thank you for considering contributing to **Temperature & Energy Consumption in Germany (rse_project2)**! 🎉

We welcome contributions from everyone. This document outlines the guidelines for contributing to this project. By participating, you are expected to uphold our **Code of Conduct**.

---

## Table of Contents

- [I want to report a bug](#i-want-to-report-a-bug)
- [I want to suggest a feature](#i-want-to-suggest-a-feature)
- [Making a contribution (Code or Documentation)](#making-a-contribution-code-or-documentation)
  - [Setting up your Development Environment](#setting-up-your-development-environment)
  - [Creating a New Branch](#creating-a-new-branch)
  - [Making Your Changes](#making-your-changes)
  - [Commit Messages](#commit-messages)
  - [Pushing Your Changes](#pushing-your-changes)
  - [Submitting a Merge Request (MR)](#submitting-a-merge-request-mr)
- [Code of Conduct](#code-of-conduct)
- [Questions?](#questions)

---

## I want to report a bug

Before submitting a new bug report, please search existing issues to see if the bug has already been reported.  
If it has, you can add a comment to the existing issue or react to it to show your support.

If no existing issue addresses your bug, please open a new issue.

When reporting a bug, please include:

- A clear and concise description of the bug.
- Steps to reproduce the behavior.
- Expected behavior.
- Actual behavior.
- Screenshots or animated GIFs (if applicable).
- Your operating system and any relevant software versions.

---

## I want to suggest a feature

Before suggesting a new feature, please search existing issues to see if the idea has already been discussed.

If it hasn't, please open a new issue.

When suggesting a feature, please describe:

- The problem it solves or the use case it addresses.
- How you envision the feature working.
- Any alternative solutions you've considered.

---

## Making a contribution (Code or Documentation)

This section guides you through the process of making a code or documentation contribution.

### Setting up your Development Environment

1. **Fork** the repository (if you plan to contribute from an external account that doesn't have direct write access). If you are a direct collaborator, you can skip this step.
2. **Clone** the repository to your local machine:

    ```bash
    git clone https://gitup.uni-potsdam.de/jadhav1/rse_project2.git
    cd rse_project2
    ```

3. **Ensure your main branch is up-to-date**:

    ```bash
    git checkout main
    git pull origin main
    ```

4. **Install dependencies and prepare environment:**

    This project is implemented in Python using Jupyter notebooks.  
    It is recommended to use a virtual environment (e.g., `venv` or `conda`).

    - Install Python (version *e.g., 3.9+*) if not already installed.
    - Install dependencies:

      ```bash
      pip install -r requirements.txt
      ```

    - If `requirements.txt` doesn't exist, you can manually install:

      ```bash
      pip install pandas numpy matplotlib seaborn jupyter
      ```

    - Ensure `jupyter` is installed to work with notebooks.
    - The expected data structure is `/data/raw`.

---

### Creating a New Branch

Always create a new branch for your changes:

```bash
git checkout -b feature/your-feature-name         # For new features
git checkout -b bugfix/your-bug-fix-description   # For bug fixes
git checkout -b docs/your-doc-update              # For documentation changes
```
---

### Tip: Include the issue number
If your contribution directly relates to an open issue, include the issue number in the branch name (e.g., `feature/issue-123-implement-x-feature`).

---

## Making Your Changes

- Work on your changes within your new branch.
- Make small, incremental commits (see below for commit message guidelines).
- **Data Integrity:** Data sources must remain unaltered from their original form after acquisition. Any transformations should be explicitly documented.
- **Documentation:** Each analysis step should be accompanied by markdown cells explaining logic, assumptions, and outcomes within Jupyter notebooks.
- **Usability:** Code should be clean and well-commented, with clear file organization (`/data`, `/notebooks`, `/docs`).
- Test your changes thoroughly before submitting.

---

## Commit Messages

- Write clear, concise, and descriptive commit messages.
- Use the **imperative mood** ("Add feature" not "Added feature").
- Keep the subject line (first line) brief (50–72 characters) and summarize the commit's purpose.
- Leave a blank line after the subject line.
- Provide a more detailed explanation in the body if necessary.
- If your commit relates to an issue, include keywords like:

  - `Closes #IssueNumber`
  - `Fixes #IssueNumber`
  - `Resolves #IssueNumber`

  This will **automatically close** the issue when your changes are merged.

### ✅ Example Commit Message

```
Feat: Add user profile management

This commit introduces the basic structure for user profile management,
allowing users to view and edit their personal information.

- Added UserProfile model.
- Created API endpoints for GET and PUT user profiles.
- Implemented basic validation for profile data.

Closes #45
```

---

## 🚀 Pushing Your Changes

Once you've committed your changes, push your branch to the remote repository:

```bash
git push origin your-branch-name
```

If it's the first time you're pushing this branch, Git will likely ask you to set the upstream branch:

```bash
git push --set-upstream origin your-branch-name
```

---

## 🔀 Submitting a Merge Request (MR)

After pushing your branch:

1. Go to [https://gitup.uni-potsdam.de](https://gitup.uni-potsdam.de) and navigate to the `rse_project2` repository.
2. You should see a prompt to create a **Merge Request** from your new branch to the `main` branch.
3. Fill out the Merge Request description:
   - Reference the issue it solves (e.g., `Closes #2` if this MR is for Issue #2).
   - Provide a **clear summary** of your changes.
   - Include any relevant **screenshots**, **steps to test**, or **context for reviewers**.
   - Assign **reviewers** (if you know who should review your code).
   - Select the option to **delete the source branch after merging**, if available.

---

## 📜 Code of Conduct

Please note that this project has a **Code of Conduct**.  
By participating in this project, you agree to **abide by its terms**.  
We are committed to fostering an **open and welcoming environment**.

---

## ❓ Questions?

If you have any questions:

- Feel free to open an **issue** on the repository, or
- Contact **Ishali Mahendra Jadhav** or the **project maintainers**.

---

**Thank you for your contributions!** 🙌
