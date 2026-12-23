# QA Automation Support — Interview Pack

Role level: individual contributor  
Focus: offshore QA support, automation scripting, Python, databases, Linux/Unix, job scheduling, task priority, and simple business processes

Assumption: this is a hands-on QA role. The interviewer wants a candidate who can test a clear module, write a small Python or SQL check, run or check a scheduled job, and tell an offshore teammate exactly what failed. The role is about well-defined processes. Answers should be practical and specific.

Say this in the first minute:

> I support QA by testing modules against the agreed process, writing simple automation for the checks we repeat, and helping the offshore team with clear steps, evidence, and defects. I use Python for scripts, SQL to check the database, and Linux commands to see whether a job ran. I decide what to test first by risk and by what blocks the next step. I keep the work simple: one process, one expected result, one piece of proof.

---

## 1. What this job is asking for

| Expectation | What they want to hear | What you should be able to show |
| --- | --- | --- |
| Offshore QA support | You can hand over work, review results, and unblock a teammate in another time zone | A handover note, a defect, a daily status |
| Automation testing | You automate repeated checks and still know what the test proves | A small script or automated case with an assertion |
| Scripting, preferably Python | You can write and read a short script | Read a file, check a value, print pass or fail, handle a missing file |
| Database | You can check whether the application saved the right row | A SELECT, a count, a join, a null check |
| Linux / Unix | You can find a log, check a file, and see a process or cron entry | `ls`, `tail`, `grep`, permissions, `crontab -l` |
| Job scheduling | You know when a job runs, whether it succeeded, and what to do if it failed | Schedule, dependency, exit code, rerun |
| Task priority | You can say what goes first and what can wait | A same-day example with three tasks |
| Individual contributor | You own your assigned work and ask early when blocked | A clear daily update |
| Simple modules and processes | You test the happy path, the main negative path, and the saved data | Login, create order, update status, search |

Hidden skills they may still ask:

- How you write a test case
- Positive, negative, and boundary checks
- Regression after a fix
- Defect severity and priority
- Test data
- API status codes, if the module has an API
- Git at the level of pull, commit, and not overwriting someone else's work
- Time zones between onshore and offshore

---

## 2. How to answer

Use four short steps.

1. **What I check.** Name the module and the expected result.
2. **How I check it.** Screen, API, database, or log.
3. **A real example.** Give numbers, a status, or a file name.
4. **What I do if it fails.** Defect, evidence, and who I tell.

Useful sentences:

- "I would start with the happy path, because the rest of the flow depends on it."
- "I would confirm the screen and then confirm the database row."
- "I would check the job log before I rerun the job."
- "I would send the offshore team the steps, the data, and the actual result."

---

## 3. Offshore QA team support

**Simple story.** The onshore tester finishes the day and the offshore team continues the same module overnight. Support means the next person can run the same test without guessing.

### What good support looks like

A handover includes:

- Module and build number
- What passed and what failed
- Test data, such as user id `QA1001` and order id `ORD-45021`
- Steps already done
- Open defects and who owns them
- What the offshore team should run next
- What must wait for a fix

**Real example.**

Onshore tested "Create customer" on build 2.4.1. Happy path passed. A blank email was accepted, which is a defect. The handover says:

```text
Build: 2.4.1
Module: Create customer
Passed: valid customer, customer id C-9081 saved with status ACTIVE
Failed: blank email is accepted. Defect DEF-118. Screenshot and request attached.
Data: use email qa.user+9081@example.com. Do not reuse C-9081.
Next: offshore team, run search customer and update phone for C-9081.
Blocked: do not retest blank email until DEF-118 is fixed.
```

### Time zones

If the offshore team starts when you finish, your last hour is for the handover, not for starting a new long test. Write the status before you leave. If a job is scheduled overnight, say who checks the result in the morning.

### Reviewing offshore results

Do not only read "passed." Ask for the evidence: screenshot, response, database row, or log line. If the result says passed and the database still shows the old status, the test did not pass.

### Common interview question

**How do you support an offshore QA team?**

I make the work easy to continue. I share the build, the test data, the cases that passed, and the defects with steps and evidence. I write what they should run next and what is blocked. I stay available for a short overlap when the schedule allows, and I answer with the exact screen or log, not with a general comment. I review their results against the expected data, including the database when the process saves a record.

---

## 4. Testing a simple module

**Simple story.** A module is one piece of the application, such as login, search, or create order. You prove that the module does the agreed job for normal input, rejects bad input, and saves the right data.

### What to cover for a simple process

| Check | Example for "Create order" |
| --- | --- |
| Happy path | Valid customer and one item create order `ORD-45021` with status `NEW` |
| Required field | Missing customer id shows an error and creates no order |
| Invalid value | Quantity `0` or `-1` is rejected |
| Boundary | Quantity `1` is accepted if the minimum is 1 |
| Data saved | `orders` table has `ORD-45021`, quantity 1, status `NEW` |
| Search | The new order appears in order search |
| Next status | Confirm changes status from `NEW` to `CONFIRMED` |
| Regression | After a fix, create order and the old search still work |

### Test case shape

```text
ID: TC-ORD-001
Title: Create order with valid customer and quantity 1
Precondition: Customer C-9081 exists and is ACTIVE
Steps:
  1. Open Create Order
  2. Enter customer C-9081
  3. Enter item SKU-10 and quantity 1
  4. Submit
Expected:
  - Screen shows order id and status NEW
  - Database row exists for that order id
  - Quantity is 1
```

### Interview answer

**How do you test a simple module?**

I read the process and write the expected result first. I run the happy path, then the required-field and invalid-value cases. I check the screen and, when the process stores data, I check the database. I record pass or fail with evidence. If a case fails, I raise a defect with steps, data, actual result, and expected result. After the fix, I retest that case and a small regression set around it.

**Real example.** Login module. Valid user `qa.user` and the correct password open the home page. A wrong password shows "Invalid credentials" and does not open the home page. A blank password shows "Password is required." I also check that five wrong attempts lock the account if that is the written rule. I do not invent a lock rule if the requirement does not have one.

---

## 5. Automation testing

**Simple story.** Automation repeats a check the same way every time. It is useful for login, create order, and a database count that the team runs on every build. It does not replace the first careful test of a new rule.

### What to automate first

Automate a check when:

- The steps are stable
- The expected result is clear
- The team repeats it on every build
- A failure is easy to understand

Keep a check manual when the screen is still changing every day or the result needs a person to judge a new layout.

### A simple automated check

```python
def test_create_order_saves_status_new(api, db):
    response = api.post("/orders", json={
        "customer_id": "C-9081",
        "sku": "SKU-10",
        "quantity": 1,
    })
    assert response.status_code == 201
    order_id = response.json()["order_id"]
    row = db.fetch_one(
        "SELECT status, quantity FROM orders WHERE order_id = %s",
        (order_id,),
    )
    assert row["status"] == "NEW"
    assert row["quantity"] == 1
```

**What you say.** "The test creates one order, checks the API status, then checks the database. If the screen says success and the row is missing, the test fails."

### Automation habits

- Use stable test data or create data in the test and clean it up.
- Assert the result. A script that only clicks and never checks is not a test.
- Keep one test focused on one behavior.
- When a test fails, read the assertion and the log before you change the test.
- Do not change an expected result just to make a red test green.

### Interview answer

**What is the difference between manual testing and automation testing?**

Manual testing is a person following the steps and judging the result. Automation testing is a script that performs the steps and checks the expected result. I use manual testing to understand a new module and to explore unclear behavior. I use automation for stable, repeated checks such as login and create order. Both need a clear expected result and evidence.

---

## 6. Python scripting

**Simple story.** A script is a short program that does one QA job: read a file, call an API, check a value, and write pass or fail.

### Python you should be able to write

```python
from pathlib import Path

def check_status_file(path: str) -> int:
    file_path = Path(path)
    if not file_path.is_file():
        print(f"FAIL missing file: {path}")
        return 1
    text = file_path.read_text(encoding="utf-8").strip()
    if text == "SUCCESS":
        print("PASS job status is SUCCESS")
        return 0
    print(f"FAIL job status is {text!r}")
    return 1

if __name__ == "__main__":
    raise SystemExit(check_status_file("/data/jobs/order_load.status"))
```

Walk through it:

- `Path` points at the status file.
- If the file is missing, the script prints FAIL and returns 1.
- If the file contains `SUCCESS`, it prints PASS and returns 0.
- Any other text is a failure.
- The scheduler can read the exit code.

### Other Python points

| Topic | Simple meaning | QA use |
| --- | --- | --- |
| Variable | A named value | Store order id |
| List | An ordered collection | Store failed case ids |
| Dictionary | Key and value | Store one database row |
| `if` | A decision | Pass or fail |
| Loop | Repeat | Check each row in a file |
| Function | A reusable step | `check_status_file` |
| Exception | An error you handle on purpose | File missing, bad number |
| File read | Open and read text | Read a result file |
| `assert` | Stop if the check is false | Automated test |

### Interview answer

**Write or explain a Python check you would use in QA.**

I would write a small function that takes the input, checks one expected result, and returns a clear pass or fail. For a nightly job, I check that the status file exists and contains `SUCCESS`. If the file is missing, I fail the check and say the file name. I do not treat a missing file as a pass. I keep the script short so the offshore team can read it and run it.

**Real example.** A CSV of orders has columns `order_id,status`. The process says every row for today must be `CONFIRMED` after the confirm job. A script reads the file, counts rows that are not `CONFIRMED`, and fails if that count is greater than zero. It prints the first few bad order ids so the defect is easy to raise.

---

## 7. Database checks

**Simple story.** The screen can say "Order created" while the database has no row, or has the wrong status. A database check proves what was saved.

### SQL you should know

```sql
-- Did the order save?
SELECT order_id, customer_id, status, quantity
FROM orders
WHERE order_id = 'ORD-45021';

-- How many orders were created today?
SELECT COUNT(*) AS order_count
FROM orders
WHERE created_date = DATE '2026-03-13';

-- Which orders are missing a customer?
SELECT order_id
FROM orders
WHERE customer_id IS NULL;

-- Does every order point to a real customer?
SELECT o.order_id
FROM orders o
LEFT JOIN customers c
  ON c.customer_id = o.customer_id
WHERE c.customer_id IS NULL;
```

### What each query proves

| Query | Proves |
| --- | --- |
| `SELECT` one order | The row exists and the columns are right |
| `COUNT(*)` | The number of rows matches the expected count |
| `IS NULL` | A required field was saved |
| `LEFT JOIN` with a null match | An order points to a missing customer |

### Interview answer

**How do you use a database in testing?**

I use SQL to confirm the result that the process is supposed to store. After I create order `ORD-45021`, I select that row and check customer, quantity, and status. If the screen passed and the row is missing, I fail the test. I also use a count when the requirement says how many records a job should load. I use read-only queries for checking. I do not update production data to make a test pass.

**Real example.** The confirm job should change today's `NEW` orders to `CONFIRMED`. After the job, I run:

```sql
SELECT COUNT(*) AS still_new
FROM orders
WHERE created_date = DATE '2026-03-13'
  AND status = 'NEW';
```

If `still_new` is 3, the job did not finish the process. I take those three order ids to the log and raise a defect or a job failure, depending on whether the job itself crashed.

---

## 8. Linux and Unix

**Simple story.** The application and the scheduled jobs often run on a Linux server. You do not need to be a system administrator. You need to find the file, read the log, and see whether the job ran.

### Commands for this role

| Need | Command | What you learn |
| --- | --- | --- |
| Where am I | `pwd` | Current directory |
| What files are here | `ls -l` | Name, size, time, permission |
| Read the end of a log | `tail -n 100 job.log` | The latest result or error |
| Find an error | `grep ERROR job.log` | Lines that contain ERROR |
| Find a file | `find /data/jobs -name "order_load*"` | Whether today's file arrived |
| See a schedule | `crontab -l` | Which jobs are scheduled for this user |
| See if a process is running | `ps -ef \| grep order_load` | Whether the job is still running |
| Disk space | `df -h` | Whether a job failed because the disk is full |

### Interview answer

**How do you use Linux in QA?**

I use it to check job evidence. I list the inbound file, read the end of the job log, and search for `ERROR` or `FAILED`. I check the schedule with `crontab -l` when the project uses cron. If the job says success and the output file is missing, I treat that as a failure and share the log lines with the team. I use the access I am given. I do not change permissions on a shared server to get past a failure.

**Real example.** The order load should create `/data/out/orders_20260313.csv`. I run `ls -l /data/out/orders_20260313.csv`. The file is missing. `tail -n 50 /var/log/order_load.log` shows `ERROR input file not found`. The test fails because the input did not arrive. I tell the team the input path and attach the log line. I do not rerun the job until the input file is present.

---

## 9. Job scheduling and execution

**Simple story.** A scheduled job runs at a set time, or after another job finishes. Your work is to know the order, check the result, and report a failure with evidence.

### Words to use

| Word | Meaning |
| --- | --- |
| Schedule | When the job is supposed to run |
| Dependency | The job that must finish first |
| Execution | One run of the job |
| Success | The job finished and the result is correct |
| Failure | The job crashed, or it finished with a bad result |
| Exit code | `0` usually means success. A non-zero code means failure |
| Rerun | Run the same job again after the cause is fixed |
| Log | The record of what the job did |

### What you check after a job

1. Did the job start at the expected time?
2. Did it finish?
3. What is the exit code or status?
4. Does the log show an error?
5. Does the output file or database match the expected count and status?
6. If it failed, is the cause a missing input, a bad record, or a code error?

### Interview answer

**How do you test a scheduled job?**

I confirm the schedule and the dependency. I check that the input is ready before the job starts. After the run, I check the status, the log, and the output. A green scheduler status is not enough if the output count is wrong. If the job failed, I capture the log, the time, and the input file name. I rerun only after the cause is fixed and only if a rerun will not create duplicate records. I tell the team whether the failure blocks the next job.

**Real example.** Job `ORDER_LOAD` runs at 01:00 and must finish before job `ORDER_CONFIRM` at 02:00. On 13 March, `ORDER_LOAD` failed at 01:04 with `input file not found`. `ORDER_CONFIRM` should not be treated as a pass, because its input is incomplete. I report `ORDER_LOAD` as failed, mark `ORDER_CONFIRM` as blocked, and ask for the input file. After the file arrives, the team reruns `ORDER_LOAD`, I check the order count, and only then does `ORDER_CONFIRM` run.

---

## 10. Which task goes first, and which can wait

**Simple story.** You have more than one task. You do the task that unblocks other people or protects the main process first. You schedule the lower-risk task for later, and you say so.

### A simple priority order

1. A failure that blocks the main business process or the overnight job
2. A defect that stops other testers from continuing
3. The happy path of a module that later tests depend on
4. Negative cases for that same module
5. Regression of nearby modules
6. Nice-to-have checks, documentation cleanup, and low-risk cosmetic issues

### Interview answer

**How do you decide which task to do first?**

I look at what is blocked, what the business process needs today, and what has a deadline. If the create-order module is broken, I test and report that before I spend time on a label alignment issue. If the offshore team is waiting for test data, I prepare that data before I start a new module. If two tasks are equal, I do the one with the earlier deadline and I tell the lead what I moved to later.

**Real example.**

You have three tasks at 10:00:

1. Login is failing on the new build, and the offshore team cannot start order tests.
2. A spelling mistake is on the help page.
3. You need to add two negative cases for create order.

Login goes first, because every later test needs it and the offshore team is blocked. You tell the lead that create-order negative cases are next, and the help-page spelling can wait until the main flow is unblocked. You write that order in the status note so nobody thinks the spelling issue was forgotten.

---

## 11. Working as an individual contributor

**Simple story.** You own the tasks assigned to you. You do not need to manage the team. You do need to finish the work, report status, and raise a blocker early.

### What to show

- You pick up the assigned cases and finish them.
- You update status with pass, fail, and blocked.
- You ask a clear question when the expected result is missing.
- You do not wait until the end of the day to say you are stuck.
- You help a teammate with evidence when asked, and you still finish your own cases.

### Interview answer

**Are you comfortable working as an individual contributor?**

Yes. I take the assigned module, test it, and report the result with evidence. I plan my day from the priority list. If I am blocked by missing data or an unclear requirement, I ask early and I continue with the cases that are not blocked. I keep my defects and handover notes clear so the team can use them. I do not need to lead the project to own my part of the testing.

**Real example.** You are assigned 12 cases for order search. Eight pass. Two fail because a confirmed order does not appear. Two are blocked because the test customer was not created. You log the two defects, tell the team the customer setup is blocked, and finish the eight passed cases with evidence. You do not mark the blocked cases as passed.

---

## 12. Simple process, end to end

Use this story in the interview. It matches the role.

**Process.** A customer order moves through four simple steps:

```text
Create order -> Confirm order -> Search order -> Nightly status file
```

**Your testing.**

1. Create a valid order and check status `NEW` on the screen and in the database.
2. Confirm the order and check status `CONFIRMED`.
3. Search by order id and check that the confirmed order appears.
4. After the nightly job, check that the status file contains that order as `CONFIRMED`.

**Defect example.** Confirm succeeds on the screen, and the database still shows `NEW`. You fail the test. You attach the screen, the order id, and the SQL result. The offshore team does not continue the search test for that order until the status is fixed, because search would be testing bad data.

**Schedule example.** The nightly file job runs at 23:00. In the morning you check the log and the file. If the file is missing, search may still have passed yesterday, but the nightly process failed. You report the job failure separately from the screen tests.

---

## 13. Defects, severity, and priority

| Word | Meaning | Example |
| --- | --- | --- |
| Severity | How badly the process is broken | Login failure is high severity |
| Priority | How soon it should be fixed | A login failure on the test build is also high priority today |
| Defect | A difference between expected and actual | Blank email is accepted |

A defect report contains:

- Title
- Build
- Steps
- Test data
- Expected result
- Actual result
- Evidence
- Severity

**Real example.** Title: "Create customer accepts a blank email." Expected: the screen shows "Email is required" and no customer is saved. Actual: the screen shows success and customer `C-9102` is saved with a blank email. Severity: high, because later order emails cannot be sent. Attach the screenshot and the SQL row.

---

## 14. A normal day, as you would describe it

1. Read the handover and the build number.
2. Check whether last night's jobs succeeded.
3. Test the highest-priority module first.
4. Log defects with evidence.
5. Run the automated checks that belong to that build.
6. Update the status for the offshore team.
7. Leave a handover with what to run next and what is blocked.

---

## 15. Mock questions to practice out loud

1. Tell me about yourself for this QA role.
2. How do you support an offshore team?
3. How do you test a simple module?
4. What do you automate first?
5. Write a small Python pass-or-fail check.
6. Which SQL do you run after creating an order?
7. Which Linux command do you use to read a job log?
8. A scheduled job failed. What do you check?
9. You have three tasks. Which one goes first?
10. How do you work when you are blocked?
11. What do you put in a defect?
12. The screen passed and the database is wrong. What do you do?

---

## 16. Cheat sheet

- Test the happy path, then the main negative path, then the saved data.
- Screen result and database result must agree.
- A missing file is a failure.
- Read the log before you rerun a job.
- Check the dependency before you call the next job passed.
- Do first: blocked team, broken main process, failed overnight job.
- Do later: cosmetic issues and checks that do not block anyone.
- Handover: build, data, passed, failed, blocked, next step.
- Defect: steps, data, expected, actual, evidence.
- Individual contributor: own the assigned cases, report early, leave proof.

The practice questions, with fuller answers and examples, are in `02-questions-and-answers.md`.
