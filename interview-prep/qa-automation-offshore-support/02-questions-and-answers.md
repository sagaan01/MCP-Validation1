# QA automation support — questions and answers

Answer out loud before you read the model answer. Each item has a real example and a follow-up.

## Role and introduction

### Q1. Tell me about yourself for this QA automation support role.

**Answer.** I am a QA tester who checks simple business processes and supports the team with clear evidence. I test a module on the screen, confirm the saved data in the database, and write small Python checks for the steps we repeat. I can read a Linux log and see whether a scheduled job finished. I work as an individual contributor: I take the assigned cases, report pass or fail, and raise a blocker early. When an offshore team continues the work, I leave the build, the test data, the defects, and the next steps.

**Real example.** On a recent order flow I created order ORD-45021, confirmed that the database status was NEW, and handed the offshore team the order id and the two cases still left for search.

**Follow-up.** Which part of that work have you done yourself: screen testing, SQL, Python, or job checks?

### Q2. Why are you a fit for a role that focuses on simple, well-defined processes?

**Answer.** Simple processes still need careful testing. A clear process has a known input, a known result, and a record that should be saved. I am comfortable testing that kind of flow thoroughly: happy path, missing field, invalid value, database check, and the next step in the process. I do not need a complex workflow to do useful QA. I need the requirement, the data, and the expected result, and I can turn that into cases and a short script.

**Real example.** Create customer is a simple process. I test a valid email, a blank email, a duplicate email, and the customer row in the database. That is enough to protect the process.

**Follow-up.** What would you do if the requirement for a simple process is unclear?

### Q3. What does an individual contributor do on a QA team?

**Answer.** An individual contributor owns the assigned testing work. I do not manage the team. I execute the cases, log defects, update status, and finish what I can when one case is blocked. I ask for help with a specific question, such as a missing test customer, and I continue with the cases that are ready. My update tells the team what passed, what failed, and what is blocked.

**Real example.** I was assigned 12 search cases. Eight passed, two failed, and two were blocked because customer C-9081 was missing. I logged the defects and reported the blocker the same day.

**Follow-up.** How do you report status at the end of the day?

## Offshore QA support

### Q4. How do you support an offshore QA team?

**Answer.** I support them with a handover they can use without guessing. The handover has the build number, the module, the test data, what passed, what failed, the defect ids, and what they should run next. I also say what is blocked, so they do not retest a known failure before the fix. When I review their result, I look at the evidence, not only the word passed. If our hours overlap, I use that time for questions that are blocking them.

**Real example.** I left build 2.4.1, customer C-9081, defect DEF-118 for blank email, and the instruction to run search and update phone. I marked blank-email retest as blocked until the fix.

**Follow-up.** What do you do if the offshore result says passed and the screenshot shows an error?

### Q5. What do you include in a handover note?

**Answer.** I include the date, the build, the environment, the module, the test data, the cases completed, the defects raised, the cases still open, and the next action. I write the actual order id or customer id, not only 'created a customer.' I also write the time zone of the job if an overnight run must be checked in the morning. The note should let the next tester start in a few minutes.

**Real example.** Handover: build 2.4.1, environment QA, order ORD-45021 status CONFIRMED, search case TC-ORD-010 passed, confirm case TC-ORD-006 failed because the database stayed NEW, defect DEF-121, next step retest DEF-121 after the fix.

**Follow-up.** Where do you store the handover so the offshore team can find it?

### Q6. The offshore team is blocked because they do not have test data. What do you do?

**Answer.** I treat test data as a blocker for their assigned cases. I check whether the customer or order should already exist, and I create or request the data if that is allowed in the test environment. I send them the exact ids and the state of the data, such as customer ACTIVE. I also tell them which cases can run while the data is being prepared. I do not ask them to invent data that the process will reject.

**Real example.** Search needed an ACTIVE customer. I created C-9081 in QA, confirmed the row in the customers table, and sent the id. I told them not to use C-9000, which is CLOSED.

**Follow-up.** What if you are not allowed to create data yourself?

### Q7. How do you review work done by an offshore tester?

**Answer.** I compare the result with the expected result and the evidence. For a saved record, I check the id and the database row. For a failed case, I check that the defect has steps, data, expected result, and actual result. If a case is marked passed without evidence, I ask for the screenshot or the query result before I accept it. I give the review comment in a way they can act on.

**Real example.** A case was marked passed for order confirm. The screenshot showed CONFIRMED, but the orders table still showed NEW for ORD-45021. I reopened the case and asked for a defect.

**Follow-up.** How do you give feedback without slowing the team down?

### Q8. How do you handle a time-zone gap with an offshore team?

**Answer.** I plan the handover before my day ends, because that is when they start. I put blockers and next steps in writing. I do not start a long new test in the last half hour if the result will be incomplete. If a job runs overnight, I name who checks it in the morning. If I need an answer from them, I ask one clear question with the build and the case id.

**Real example.** At the end of my day I wrote that ORDER_LOAD runs at 01:00 and the morning check is the log plus the order count. The offshore team did not have to guess who owned that check.

**Follow-up.** What do you do if an overnight job failed and nobody checked it?

### Q9. An offshore tester raised a defect that you cannot reproduce. What do you do?

**Answer.** I do not close it just because I cannot reproduce it on the first try. I read the steps, the data, the build, and the environment. I try the same data. If it still does not fail, I ask for the screenshot, the time, and the exact input. The cause may be different data, a different build, or a timing issue. I record what I tried so the next person does not repeat the same attempt blindly.

**Real example.** They reported that search missed ORD-45021. I searched and found it. Their note used ORD-45012, a typing difference. I asked them to confirm the id from the screenshot, and the order was present.

**Follow-up.** When would you keep the defect open even if you cannot reproduce it?

## Module testing

### Q10. How do you test a simple module?

**Answer.** I start from the requirement and write the expected result. I test the happy path first, because later steps depend on it. Then I test required fields, invalid values, and one boundary if the requirement has a limit. I check the screen and the database when the module saves data. I record pass or fail with evidence. After a fix, I retest the failed case and a small set of related cases.

**Real example.** For create order, a valid customer and quantity 1 created ORD-45021 with status NEW. Quantity 0 was rejected. The orders table had quantity 1 and status NEW.

**Follow-up.** What do you test if the requirement only describes the happy path?

### Q11. What is a happy path, and why do you run it first?

**Answer.** The happy path is the normal successful flow with valid data. I run it first because it proves the module can do its main job. If create order fails, confirm and search cannot be trusted yet. A passing happy path gives me a real order id to use in the next cases. I still do not stop there. I also test the main invalid inputs.

**Real example.** Happy path: customer C-9081, item SKU-10, quantity 1. The screen showed ORD-45021 and status NEW, and the database matched.

**Follow-up.** Can a happy path pass on the screen and still fail the test?

### Q12. What negative tests would you run for a login module?

**Answer.** I test a wrong password, a blank user name, a blank password, and an unknown user. The expected result is an error message and no home page. If the requirement has a lockout after several failures, I test that count. I also check that a valid login still works after a failed attempt, unless the account was locked by the rule. I use a test user, not a real person's account.

**Real example.** User qa.user with a wrong password saw 'Invalid credentials' and stayed on the login page. A blank password showed 'Password is required.'

**Follow-up.** What do you check in the database or log after a failed login, if the project stores login attempts?

### Q13. How do you write a clear test case?

**Answer.** A clear test case has an id, a title, preconditions, steps, test data, and an expected result. The expected result says what the screen shows and what the database should contain. Another tester should be able to run it without asking me what I meant. I keep one main behavior in one case, so a failure points to one problem.

**Real example.** TC-ORD-001: precondition customer C-9081 is ACTIVE. Steps: open Create Order, enter C-9081, SKU-10, quantity 1, submit. Expected: order id shown, status NEW, database quantity 1.

**Follow-up.** What is the difference between a test case and a test scenario?

### Q14. What is the difference between severity and priority?

**Answer.** Severity is how badly the process is broken. Priority is how soon the team should fix it. A login failure is high severity because nobody can continue. It is also high priority if the current build is blocked. A spelling mistake can be low severity and low priority. I state both when I raise a defect, and I follow the team's scale if they already have one.

**Real example.** Blank email accepted on create customer is high severity, because later emails cannot be sent. I set priority high because order testing was waiting on customer data.

**Follow-up.** Can a low-severity defect ever be high priority?

### Q15. The screen says the order was created, but the database has no row. What do you do?

**Answer.** I fail the test. The process is not complete if the record was not saved. I capture the screen, the order id if one was shown, the time, and the SQL I ran. I raise a defect with expected result 'row exists' and actual result 'no row.' I do not continue confirm and search with that order id until the save works, because those cases would use missing data.

**Real example.** Screen showed ORD-45021. SELECT from orders for ORD-45021 returned no row. I logged DEF-130 and marked confirm as blocked.

**Follow-up.** What if the row exists but the status is wrong?

### Q16. What is regression testing?

**Answer.** Regression testing checks that a fix or a new build did not break something that already worked. After a fix for create order, I retest create order and I also retest search and confirm if they depend on that order. I do not rerun every case in the project for a small fix. I choose the cases around the change and the main happy path.

**Real example.** DEF-121 was fixed so confirm updates the database to CONFIRMED. I retested confirm, then searched for ORD-45021, and I reran create order to make sure the fix did not break the first step.

**Follow-up.** How do you choose regression cases when time is short?

### Q17. What is a boundary test?

**Answer.** A boundary test checks the edge of an allowed value. If quantity must be at least 1 and at most 10, I test 1, 10, 0, and 11. The values just inside the limit should pass. The values just outside should fail with a clear message and no saved order. I use the limit written in the requirement.

**Real example.** Quantity 1 and quantity 10 created orders. Quantity 0 and quantity 11 showed an error, and the orders table had no new row.

**Follow-up.** What if the requirement does not state a maximum quantity?

## Automation testing

### Q18. What is automation testing?

**Answer.** Automation testing uses a script or a tool to run test steps and check the expected result. I use it for stable checks that the team repeats on every build, such as login and create order. The script must assert the result. A script that only opens pages and never checks the outcome is not a useful test. I still test a new rule manually first, so I understand the expected result before I automate it.

**Real example.** An automated create-order test posts one valid order, expects HTTP 201, and checks that the database status is NEW.

**Follow-up.** Which cases would you keep manual?

### Q19. What should you automate first?

**Answer.** I automate the stable happy path that other tests depend on, and the checks that fail often when a build is bad. Login and create order are good first choices if the screens or APIs are stable. I do not start with a screen that changes every day. I also automate a database check if the team repeats the same SQL after every job.

**Real example.** The team ran login and create order manually on every build. Those two became the first automated checks. The new discount screen stayed manual until the layout stopped changing.

**Follow-up.** How do you decide that a test is stable enough to automate?

### Q20. An automated test failed. What do you do before you change the test?

**Answer.** I read the failure message and the assertion. I check the build, the test data, and whether the environment is up. I rerun the case once if the failure looks like a temporary environment issue, and I record that rerun. If the application result is wrong, I raise a defect. I do not change the expected result to match the wrong application behavior. I change the test only when the requirement or the test itself is wrong.

**Real example.** The test expected status NEW and the database had status null. The application had a defect. I left the test red and logged DEF-141.

**Follow-up.** When is it correct to update an automated test?

### Q21. What is an assertion?

**Answer.** An assertion is the check that decides pass or fail. It compares the actual result with the expected result. If the assertion is false, the test fails. In QA, the assertion should check the business result, such as status NEW or a visible order id, not only that a page opened.

**Real example.** assert row['status'] == 'NEW' fails the test if the saved status is CONFIRMED or blank.

**Follow-up.** What happens if a test has no assertion?

### Q22. How do you keep automated tests from depending on old data?

**Answer.** I create the data the test needs, or I use a known test record that the case resets. I do not depend on an order that another tester may change. If the test creates an order, I use a unique customer email or I clean up the record after the test when the environment allows it. I write the data rule in the test name or the comment so the offshore team understands it.

**Real example.** The create-customer test used email qa.user+20260313@example.com so it did not collide with yesterday's customer.

**Follow-up.** What do you do if the test environment cannot delete data?

### Q23. What is the difference between a smoke test and a full regression suite?

**Answer.** A smoke test is a short set of checks that tells us whether the build is usable. It usually covers login and the main happy path. A regression suite is wider. It rechecks the modules around a change. I run smoke first. If login fails, I stop and report the build as blocked, and I do not spend the morning on the full suite.

**Real example.** Build 2.4.2 failed login. I reported the build as blocked and did not run the 40 order cases until login was fixed.

**Follow-up.** Who decides which cases are in the smoke set?

## Python

### Q24. Why is Python useful for this QA role?

**Answer.** Python is useful for small scripts that repeat a check. I can read a file, call an API, compare a status, and print pass or fail. I can also query a database if the project provides a driver. A short script is easier for an offshore teammate to run than a long manual checklist, as long as the script says clearly what failed.

**Real example.** A Python script read /data/jobs/order_load.status and failed the run because the file contained FAILED instead of SUCCESS.

**Follow-up.** What would you automate with Python first on a new project?

### Q25. Explain a simple Python script that checks a job status file.

**Answer.** The script checks whether the file exists. If the file is missing, it prints FAIL and returns exit code 1. If the file contains SUCCESS, it prints PASS and returns 0. Any other text is a failure. The scheduler or the tester can use the exit code. I keep the file path in one place so the team can point it at today's file.

**Real example.** The file order_load.status contained FAILED. The script printed FAIL job status is 'FAILED' and returned 1. I attached that output to the job defect.

**Follow-up.** Why is a missing file a failure and not a pass?

### Q26. What is the difference between a list and a dictionary in Python?

**Answer.** A list is an ordered collection of values, such as a list of failed order ids. A dictionary stores pairs of keys and values, such as one database row with keys order_id and status. I use a list when I need to collect many results. I use a dictionary when I need to read a named field.

**Real example.** failed_ids = ['ORD-1', 'ORD-2'] is a list. row = {'order_id': 'ORD-1', 'status': 'NEW'} is a dictionary. I read row['status'] to check the status.

**Follow-up.** How would you store several database rows?

### Q27. How do you handle a missing file in a Python QA script?

**Answer.** I check that the file exists before I read it. If it is missing, I print the path, mark the check as failed, and return a non-zero exit code. I do not catch the error and continue as if the job passed. A missing result file usually means the job did not finish or wrote the file somewhere else.

**Real example.** Path('/data/out/orders_20260313.csv').is_file() was false. The script printed FAIL missing file and the morning check stopped.

**Follow-up.** What do you check next after the script reports a missing file?

### Q28. What does an exit code mean?

**Answer.** An exit code is the number a script returns when it finishes. Zero usually means success. A non-zero code means failure. A scheduler uses that code to mark the job passed or failed. I make my QA script return 0 only when the check passed, and 1 when the file is missing or the status is wrong.

**Real example.** The status file said SUCCESS, the script returned 0, and the scheduler marked the check passed. The next morning the file said FAILED and the script returned 1.

**Follow-up.** What should you do if the script prints FAIL and still returns 0?

### Q29. How do you read a CSV in a simple QA check?

**Answer.** I open the file, read the header, and check each row for the expected status or a required field. I count the rows that fail and I print a few bad ids. I fail the check if the bad-row count is greater than zero. I also fail the check if the file is empty when the process should have produced rows.

**Real example.** orders_20260313.csv had 100 rows. Three rows had status NEW after the confirm job. The script printed those three order ids and failed.

**Follow-up.** What do you do if the header column name changed?

### Q30. What is an exception, and how should a QA script handle one?

**Answer.** An exception is an error that stops the normal flow, such as a missing file or a value that is not a number. I handle the errors I expect, print a clear message, and fail the check. I do not hide every error and print PASS. If the error is unexpected, I let the script fail and I keep the error text for the defect or the job note.

**Real example.** A quantity field contained 'two'. The script printed FAIL quantity is not a number on row 14 and returned 1.

**Follow-up.** Why is it risky to catch every exception and continue?

### Q31. How would you check that every order status in a list is CONFIRMED?

**Answer.** I loop through the rows and compare each status with CONFIRMED. I collect the order ids that do not match. If the list of bad ids is empty, the check passes. If it is not empty, the check fails and I print the ids. This is the same logic I would use on database rows or CSV rows.

**Real example.** Rows ORD-1 CONFIRMED, ORD-2 NEW, ORD-3 CONFIRMED. The check failed and printed ORD-2.

**Follow-up.** How would you also fail the check if the list is empty?

## Database

### Q32. How do you use SQL in testing?

**Answer.** I use SQL to check what the application saved. After a create or update, I select the row by its id and compare the important columns with the expected values. I use COUNT when the requirement gives a number of records. I use a null check for required fields. I use read-only queries in a shared environment unless the test plan says I may prepare data.

**Real example.** After confirm, SELECT status FROM orders WHERE order_id = 'ORD-45021' returned CONFIRMED. That matched the screen.

**Follow-up.** What do you do if you do not have database access?

### Q33. Write a query to check that an order was saved.

**Answer.** I select the columns the requirement cares about, filtered by the order id from the test. I check customer id, quantity, and status. If no row comes back, the save failed. If a row comes back with the wrong status, the save or the later update failed. I put the order id in the defect.

**Real example.** SELECT order_id, customer_id, status, quantity FROM orders WHERE order_id = 'ORD-45021'; returned C-9081, NEW, and 1.

**Follow-up.** Why do you filter by order id instead of selecting the whole table?

### Q34. What is the difference between WHERE and HAVING?

**Answer.** WHERE filters rows before grouping. HAVING filters groups after GROUP BY. For a simple QA check, I mostly use WHERE, for example status = 'NEW'. I use HAVING when I group and then keep only the groups that break a rule, such as a customer id that appears more than once.

**Real example.** SELECT customer_id, COUNT(*) FROM orders GROUP BY customer_id HAVING COUNT(*) > 5; lists customers with more than five orders. That is a group filter, so it uses HAVING.

**Follow-up.** Which clause would you use to find orders with a null customer id?

### Q35. How do you find duplicate records?

**Answer.** I group by the business key and keep groups with a count greater than 1. For orders, the key might be order_id. If the same order id appears twice, the process saved a duplicate. I select the key and the count, and I attach those ids to the defect.

**Real example.** SELECT order_id, COUNT(*) FROM orders GROUP BY order_id HAVING COUNT(*) > 1; returned ORD-45021 with count 2 after a job rerun.

**Follow-up.** What would you check in the job log after you find a duplicate?

### Q36. How do you check that every order has a valid customer?

**Answer.** I left join orders to customers and look for orders whose customer id does not match a customer row. Those orders are orphans. I also check for a null customer id. Either result fails the data check. I report the order ids.

**Real example.** LEFT JOIN customers showed ORD-45088 with customer_id C-9999 and no matching customer. I raised a defect with that order id.

**Follow-up.** Why is a LEFT JOIN useful here?

### Q37. What is a primary key?

**Answer.** A primary key uniquely identifies a row. In an orders table, order_id is often the primary key. Two rows should not share the same order id. In testing, I use the primary key to find the exact row I created, and I treat a duplicate primary key as a serious data problem.

**Real example.** The test created ORD-45021. I selected WHERE order_id = 'ORD-45021' and expected one row.

**Follow-up.** What is the difference between a primary key and a normal column?

### Q38. The job says it loaded 100 orders, but COUNT(*) returns 98. What do you do?

**Answer.** I fail the check and investigate the gap of 2. I compare the input file count with the table count. I look for rejected rows, a filter, or a failed insert in the log. I do not mark the job passed because the scheduler said success. I report the expected count, the actual count, and the evidence.

**Real example.** The input file had 100 orders. The table had 98. The log showed 2 rows rejected for a blank customer id. I reported the two rejected ids and the count gap.

**Follow-up.** When would a count difference be expected?

## Linux and Unix

### Q39. How do you use Linux in this QA role?

**Answer.** I use Linux to check files, logs, and jobs. I list the output file, read the end of the log, and search for ERROR. I check the schedule if the project uses cron. I use the access I am given. My goal is evidence for a pass or fail, not server administration.

**Real example.** tail -n 50 /var/log/order_load.log showed ERROR input file not found. I used that line in the job failure note.

**Follow-up.** What do you do if you do not have permission to read the log?

### Q40. Which command do you use to read the latest lines of a log?

**Answer.** I use tail. tail -n 100 job.log shows the last 100 lines, which is usually where the latest run finished or failed. If I need a specific word, I use grep, for example grep ERROR job.log. I copy the relevant lines into the defect or the handover.

**Real example.** tail -n 100 /var/log/order_confirm.log showed the run ended with status FAILED at 02:06.

**Follow-up.** How do you find yesterday's error if the log is long?

### Q41. How do you check whether today's output file was created?

**Answer.** I list the file with ls -l and look at the name, the size, and the time. A missing file is a failure. A file with size 0 is also a failure if the process should have written rows. I compare the file time with the job schedule so I know it came from today's run.

**Real example.** ls -l /data/out/orders_20260313.csv showed the file was missing at 01:20. The job log showed the input file was not found.

**Follow-up.** What does a file size of 0 tell you?

### Q42. What does grep do?

**Answer.** grep searches text for a pattern and prints the matching lines. In QA I use it to find ERROR, FAILED, or an order id in a log. It saves me from reading the whole file. I still read the lines around the match so I understand the cause.

**Real example.** grep ORD-45021 /var/log/order_confirm.log showed that confirm started for that order and then failed on a database update.

**Follow-up.** How would you search for errors in every log in a directory?

### Q43. A job failed and the disk is full. How would you notice that?

**Answer.** I would check disk space with df -h. If the filesystem is at 100 percent, the job may have failed while writing the output or the log. I report the disk message and I do not delete shared files myself unless the runbook says I may clean a known temp folder. I tell the support owner.

**Real example.** df -h showed /data at 100 percent. The log ended with No space left on device. I reported that cause instead of calling it an application defect.

**Follow-up.** Who should clean the disk if you do not own the server?

### Q44. What is the difference between a file permission problem and an application defect?

**Answer.** A permission problem means the job user cannot read the input or write the output. The application code may be fine. I check the log for Permission denied and I check ls -l on the file. An application defect means the job ran and produced the wrong business result. I classify the failure before I raise it, so the right person fixes it.

**Real example.** The log said Permission denied for /data/in/orders.csv. ls -l showed the file was not readable by the job user. That went to support, not to the application developer as a logic bug.

**Follow-up.** What command shows the permission of a file?

## Job scheduling

### Q45. How do you test a scheduled job?

**Answer.** I confirm when the job should run and which job must finish first. I check that the input is ready. After the run, I check the status, the exit code, the log, and the output file or database. A scheduler success is not enough if the output count is wrong. If the job failed, I save the log and the time, and I say whether the next job is blocked.

**Real example.** ORDER_LOAD was scheduled for 01:00. It failed at 01:04 because the input file was missing. I marked ORDER_CONFIRM, scheduled for 02:00, as blocked.

**Follow-up.** What do you check in the morning if the job ran overnight?

### Q46. What is a job dependency?

**Answer.** A dependency means one job should run only after another job has finished successfully. If the first job failed, the second job may run on missing or old data. I check the dependency before I accept the second job as passed. If the first job failed, I mark the second job blocked or I check whether it actually ran on bad input.

**Real example.** ORDER_CONFIRM depends on ORDER_LOAD. ORDER_LOAD failed, so I did not treat a later confirm run as a valid result for that day.

**Follow-up.** What can go wrong if the second job runs anyway?

### Q47. The scheduler shows the job as successful, but the output file is missing. What do you do?

**Answer.** I fail the business check. Scheduler success only means the process ended without a crash, unless the project also checks the output. I look at the log for the output path, and I list that path. I report expected file present and actual file missing. I ask whether the job wrote to a different folder or skipped the write.

**Real example.** The scheduler showed SUCCESS for ORDER_LOAD. /data/out/orders_20260313.csv was missing. I failed the morning check and attached ls and the log.

**Follow-up.** Who do you tell first?

### Q48. When is it safe to rerun a failed job?

**Answer.** It is safe to rerun after the cause is fixed and after I know the rerun will not create duplicate records. If the job inserts rows and does not clear the partial load, a rerun can double the data. I check the runbook or ask the job owner. I rerun only the failed job, then I check the count before the next job starts.

**Real example.** ORDER_LOAD failed after inserting 40 of 100 rows. The owner said the rerun deletes that day's rows first. After the fix, the rerun loaded 100 rows and the count matched.

**Follow-up.** What do you check immediately after the rerun?

### Q49. What do you include in a job failure report?

**Answer.** I include the job name, the scheduled time, the actual start and end time, the status or exit code, the log error, the input file, and the output check. I also say which later job is blocked. I keep the report factual so the offshore or support team can continue.

**Real example.** Job ORDER_LOAD, scheduled 01:00, failed 01:04, exit code 1, error input file not found, input /data/in/orders_20260313.csv missing, ORDER_CONFIRM blocked.

**Follow-up.** Where do you save the log extract?

### Q50. How do you check a cron schedule?

**Answer.** If the project uses cron, I run crontab -l for the job user, or I read the schedule from the scheduler screen if that is what the project uses. I confirm the time and the command. I do not edit the schedule unless I am asked to. After the scheduled time, I check the log and the output.

**Real example.** crontab -l showed 0 1 * * * /opt/jobs/order_load.sh, which means 01:00 every day. I checked the log after 01:00.

**Follow-up.** What do you do if the job did not start at the scheduled time?

## Task priority

### Q51. How do you decide which task to do first?

**Answer.** I do first the task that blocks other people or stops the main process. A failed login, a failed overnight job, or missing test data for the offshore team goes before a cosmetic issue. After the blocker is handled, I do the cases that later tests depend on. I tell the lead what I moved to later, so the waiting task is visible.

**Real example.** Login was failing and the offshore team could not start order tests. I worked on login first, then create-order negative cases, and I left a help-page spelling issue for later.

**Follow-up.** What if your lead gives you a different priority?

### Q52. You have a failed nightly job, a new module to test, and a spelling defect. What is your order?

**Answer.** I check the failed nightly job first, because the morning data may be wrong and other testers may be waiting. I report the job result with the log. Then I test the new module if that is today's assigned work. The spelling defect can wait unless the lead says the release depends on it. I write this order in my status.

**Real example.** ORDER_LOAD failed at 01:04. I spent the first part of the morning on the log and the missing file. I started the new search module after I reported the job failure.

**Follow-up.** When would the new module go first?

### Q53. The offshore team is waiting for your handover, and you also have two untested cases. What do you do?

**Answer.** If their start time is close, I finish the handover first with what is already known, including the two cases that are still open. A late handover blocks several people. I then finish the two cases if my day still has time, or I leave them clearly marked as not run. I do not mark them passed.

**Real example.** At 5:30 I sent the handover with 10 cases done and 2 cases not run. I did not start a new module. The offshore team continued the 2 open cases.

**Follow-up.** What do you write for a case you did not run?

### Q54. What does blocked mean, and how is it different from failed?

**Answer.** Failed means I ran the case and the actual result did not match the expected result. Blocked means I could not run the case because something required was missing, such as a build, test data, or a fix. I do not mark a blocked case as passed or failed. I say what is blocking it and who can unblock it.

**Real example.** Confirm case TC-ORD-006 was blocked because create order failed and no order id existed. Search case TC-ORD-010 failed because a confirmed order did not appear.

**Follow-up.** When can a blocked case be run?

## Individual contributor

### Q55. How do you work when you are blocked?

**Answer.** I identify the blocker, report it early, and continue with the cases that are not blocked. I do not sit idle until the end of the day. I write the blocker in the status: missing data, environment down, or unclear expected result. When the blocker is removed, I run the waiting cases and update the status.

**Real example.** The QA environment was down for 40 minutes. I reported it, prepared test data notes, and ran the cases as soon as login worked again.

**Follow-up.** What do you do if the requirement itself is unclear?

### Q56. How do you give a daily status?

**Answer.** I say what I planned, what passed, what failed, and what is blocked. I include defect ids and the next step. I keep it short enough that the lead and the offshore team can read it quickly. I do not hide a failure inside a general 'testing in progress' line.

**Real example.** Status: build 2.4.1, create order 6 passed and 1 failed, DEF-118 blank email, search not started, offshore team can run search for ORD-45021 after confirm is retested.

**Follow-up.** What do you do if you did not finish the planned cases?

### Q57. A developer says the defect is not valid. What do you do?

**Answer.** I go back to the requirement and the evidence. If the requirement says the field is required and the application saved a blank value, the defect stays open and I show the steps and the database row. If I misunderstood the requirement, I update the case and close or correct the defect. I stay factual. I do not argue without the requirement and the evidence.

**Real example.** The developer said blank email was allowed. The requirement said email is mandatory. I attached the requirement line and the saved row C-9102 with a blank email. The defect stayed open.

**Follow-up.** What if the requirement and the developer disagree?

## Defects

### Q58. What do you put in a defect report?

**Answer.** I put a clear title, the build, the environment, the steps, the test data, the expected result, the actual result, and the evidence. I add severity. Another person should be able to reproduce the defect from the report. I include the order id or customer id when the process created one.

**Real example.** Title: Create customer accepts a blank email. Build 2.4.1. Expected: error and no row. Actual: customer C-9102 saved with blank email. Evidence: screenshot and SQL result.

**Follow-up.** What makes a defect hard to reproduce?

### Q59. What do you do after a defect is fixed?

**Answer.** I retest the failed case on the new build with the same data or equivalent data. I check the screen and the database. If it passes, I close the defect or mark it ready to close, following the team rule. I also run a small regression around the change. If it still fails, I reopen the defect with the new evidence.

**Real example.** DEF-118 was fixed in build 2.4.2. Blank email now shows 'Email is required' and no row is saved. I retested a valid customer as well, and that still passed.

**Follow-up.** Do you retest only the failed step?

## Scenarios

### Q60. Walk me through testing create order, confirm, and search.

**Answer.** I create a valid order and check status NEW on the screen and in the database. I confirm that order and check status CONFIRMED in both places. I search by the order id and check that the confirmed order appears with the same status. I also run one negative case, such as confirm without an order id, and I expect an error. If any step fails, I stop the dependent steps and raise a defect.

**Real example.** ORD-45021 was created as NEW, confirmed as CONFIRMED, and found by search. A second confirm attempt with a blank order id showed an error and did not change any row.

**Follow-up.** Which step would you automate first?

### Q61. The nightly job should write one row per confirmed order. The file has fewer rows than the database. What do you do?

**Answer.** I fail the job check and measure the gap. I count confirmed orders for that date and count the file rows. I look for a filter, a late status update, or a job error. I take a sample order id that is in the database and missing from the file, and I search the log for that id. I report the two counts and the sample id.

**Real example.** The database had 100 confirmed orders. The file had 97 rows. ORD-45021 was confirmed and missing from the file. The log showed the job stopped after 97 writes.

**Follow-up.** Would you rerun the job immediately?

### Q62. Login works, but the offshore team says create order fails for them. What do you check?

**Answer.** I check whether they used the same build, the same environment, and the same test data. I try their customer id. I ask for the screenshot and the time. The cause may be a customer that is not ACTIVE, a missing item, or a build that was deployed after my test. I record the difference instead of assuming their result is wrong.

**Real example.** They used customer C-9000, which is CLOSED. My test used C-9081, which is ACTIVE. Create order correctly rejected the closed customer. I sent them the ACTIVE customer id and asked them to rerun.

**Follow-up.** What if their customer was ACTIVE and the order still failed?

### Q63. You are asked to test only the happy path because the release is today. What do you do?

**Answer.** I run the happy path first and I say clearly what I did not test. If time remains, I run the highest-risk negative case, such as a missing required field. I do not mark untested cases as passed. I tell the lead the remaining risk in one or two sentences so the release decision is informed.

**Real example.** I tested create order happy path and confirm happy path. I reported that blank customer and quantity 0 were not run. The lead accepted that risk for a small internal release.

**Follow-up.** Which negative case would you fight to keep?

### Q64. An automated test passed, but a manual tester found the wrong status. What do you do?

**Answer.** I compare what the automated test asserted with what the manual tester saw. The test may be checking only the screen message and not the database. I reproduce the manual case, check the row, and if the status is wrong I raise a defect. I also update the automated test so it checks the saved status, after I confirm the requirement.

**Real example.** The automated test asserted that the page showed 'Success.' The database status stayed NEW after confirm. I logged the defect and added a database assertion to the test.

**Follow-up.** Why can a green automated test still miss a defect?

### Q65. How would you test a simple search process?

**Answer.** I search with a known order id and expect that order. I search with an unknown id and expect a clear no-result message. I search with a blank id and expect a validation message if the requirement says the field is required. I check that the result shows the same status as the database. I use an order I created, so I know the expected status.

**Real example.** Search for ORD-45021 returned status CONFIRMED, matching the database. Search for ORD-00000 showed 'No order found.'

**Follow-up.** What do you test if search can also use customer id?
