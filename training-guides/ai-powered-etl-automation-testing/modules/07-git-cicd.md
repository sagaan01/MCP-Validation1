# Module 7 — Git, GitHub, and CI/CD Pipeline

2 sessions. Goal: keep the framework in version control and run the 22 tests on every change.

Live workflow: `.github/workflows/etl-training-labs.yml`

---

## Session 1 — Git and GitHub

**Layman story.** Git is the lab notebook. Every saved version of a check has a name, an author, and a way back. GitHub is the shared shelf where the team reviews that notebook.

### Questions and answers

**Q1. What is Git?**  
A. A version-control tool. It records snapshots of files.

**Q2. What is GitHub?**  
A. A hosted Git service with pull requests, reviews, and Actions.

**Q3. What is a repository?**  
A. The project folder plus its history.

**Q4. What is a commit?**  
A. A saved snapshot with a message. Example: `Add default-status check for blank customer status`.

**Q5. What is a branch?**  
A. A movable line of work. `main` stays stable. A feature branch holds the new check.

**Q6. What is a pull request?**  
A. A request to merge a branch after review and CI.

**Q7. Write the daily commands.**

```bash
git checkout -b feature/default-status-check
git add labs/etl_checks.py tests/test_online_22.py
git commit -m "Fail the load when blank status is not defaulted"
git push -u origin feature/default-status-check
```

**Q8. What is `git status` for?**  
A. It shows changed, staged, and untracked files.

**Q9. What is `git diff` for?**  
A. It shows the exact line changes before you commit.

**Q10. Why should mapping rules live in Git?**  
A. RAG, tests, and reviewers then use the same approved text.

**Q11. What should never be committed?**  
A. Passwords, API keys, `.env` files with secrets, and full production extracts.

**Q12. What is a merge conflict?**  
A. Two branches changed the same lines. You edit the file, keep the right result, and commit the resolution.

**Q13. What is `.gitignore` for?**  
A. It keeps local noise out of Git, such as `.venv`, `__pycache__`, and `.env`.

---

## Session 2 — CI/CD with GitHub Actions and Jenkins

**Layman story.** CI is the night guard for code. Every pull request installs the lab, runs the 22 tests, and runs the live examples. A red test blocks the merge.

**CD** means the approved build is delivered onward. For this framework, that can mean publishing the test pack or running it in QA after merge.

### Live pipeline

The workflow in this repo:

1. Check out the code.
2. Install Python 3.12 and Java 21.
3. Install `labs/requirements.txt`.
4. Run `pytest tests/test_online_22.py`.
5. Run `labs/run_live_examples.py`.

### Questions and answers

**Q1. What is CI?**  
A. Continuous integration. Each change is built and tested automatically.

**Q2. What is a pipeline?**  
A. The ordered jobs: install, test, report, and optionally deploy.

**Q3. What is GitHub Actions?**  
A. GitHub's CI runner. The YAML workflow says when to run and which commands to run.

**Q4. What is Jenkins?**  
A. A CI server many enterprises already use. A Jenkinsfile can run the same `pip install` and `pytest` commands.

**Q5. What should fail the pipeline?**  
A. A failed test, a missing dependency, or a live example crash.

**Q6. Where do CI secrets live?**  
A. In GitHub Actions secrets or the Jenkins credential store. The log must not print them.

**Q7. What notification do you want?**  
A. A failed run message to the team channel or email, with the failed test name.

**Q8. Why run the same tests locally and in CI?**  
A. The laptop result and the pipeline result should match. If they differ, the environment is the defect.

**Q9. What is a quality gate?**  
A. A required check before merge or promotion. The 22 tests are the gate for this guide.

**Q10. How does CI protect the ETL framework?**  
A. A change that stops detecting C004 or C001 fails the suite before it reaches QA.

**Q11. What is the difference between CI and a data-load schedule?**  
A. CI tests the framework code. The batch schedule runs the checks against that night's data.

**Q12. What do you do when CI fails?**  
A. Read the failed test, reproduce it locally, fix the code or the expectation, and push again.

---

## Practice

1. Explain the workflow file in your own words.
2. Run the 22 tests locally.
3. Say what you would add next: HTML report upload, and a QA job that runs against the environment YAML.
