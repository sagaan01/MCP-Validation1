# Practice questions (30)

Each item has an answer, a real example, and a follow-up. Say the answer before you read it.

## Q0001. [Senior] Spoken interview

**Question.** How do you reconcile two trade populations?

**Answer.** I confirm the as-of date, the population filter, the currency, and the sign. I check nulls and duplicates on the business key. I compare count, distinct keys, and signed sum. I full-outer-join on the key and split missing, unexpected, and matched. On matched keys I compare notional with a Decimal tolerance. I tie any gap to rejects or approved adjustments. Unexplained gaps fail an official run.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0002. [Senior] Spoken interview

**Question.** How do you find root cause of a break?

**Answer.** I trace the number backward: report, mart, stage, landing, header, source. I record count and sum at each boundary. The first boundary that moves is where I work. I then look for duplicates, filters, rejects, sign, currency, and timing. I stop when the keys and the amount are explained or I have a named open item.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0003. [Senior] Spoken interview

**Question.** How do you use Python and SQL together?

**Answer.** Python handles the file contract, typing, orchestration, logging, and exit code. SQL handles large joins and aggregations close to the mart. Both use the same grain and the same as-of date. I do not reimplement a 100-million-row join in pandas if the database can return the break rows.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0004. [Senior] Spoken interview

**Question.** How do you test a reconciliation change?

**Answer.** I add or update a fixture that represents the defect, assert the break class and the amount, and assert the exit code. I run the existing uniqueness, tolerance, and idempotency tests. CI must pass before the package is deployed. I watch the next official as-of date.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0005. [Senior] Spoken interview

**Question.** What do you do when the job is green and the report is empty?

**Answer.** I treat that as a failed control until I prove an empty population is expected. I check file arrival, upstream status, filters, and whether an exception was swallowed. A two-second success with rows=0 is suspicious. Official mode should have exited 1 on a missing required file.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0006. [Senior] Spoken interview

**Question.** How do you explain a VaR move?

**Answer.** I reconcile positions to the trade source and to yesterday, by book. I check for a dropped desk, a double load, a sign error, a stale price, and a mapping gap. If those inputs tie, I hand the remaining move to the model owner with that evidence. I do not start by editing model parameters.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0007. [Senior] Spoken interview

**Question.** How do you handle duplicates?

**Answer.** I stop the amount compare and list the keys with count greater than 1, plus their notionals. Official mode fails. The load should not publish duplicate grain. The permanent fix is a uniqueness rule before merge and, if appropriate, a database constraint.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0008. [Senior] Spoken interview

**Question.** How do you handle null keys?

**Answer.** They fail a mandatory-key rule. I do not coalesce them into a default id. I count them separately because COUNT DISTINCT ignores nulls. An inner join would drop them, so I use an outer compare that keeps them visible.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0009. [Senior] Spoken interview

**Question.** How do you design logging?

**Answer.** Structured lines with run_id, as_of_date, rule_id, status, and counts. Failures include a small key sample. Secrets stay out. The exit code matches the summary. Splunk or the scheduler can group by rule_id over the week.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0010. [Senior] Spoken interview

**Question.** How do you make a rerun safe?

**Answer.** The write path is idempotent for the as-of date. I verify whether the failed run committed. I replace that date rather than append. I run twice in a test environment and expect one copy. Then I rerun production for that date only.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0011. [Senior] Spoken interview

**Question.** What is your first automated release if the team is manual today?

**Answer.** File presence, schema, key uniqueness, null keys, and notional by book, with evidence and a failing exit code. I run it beside Excel until the results agree. Then I retire the manual tie-out for those rules and add key-level completeness next.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0012. [Senior] Spoken interview

**Question.** How do you work with DevOps?

**Answer.** I bring the version, run_id, and failing rule. I separate code, feed, and environment. I ask for the scheduler status and the file time. I keep the package pin and the rollback path. After the incident I add the fixture and the runbook line.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0013. [Senior] Spoken interview

**Question.** What does production support need from your job?

**Answer.** A runbook, a clear exit code, a break table they can query, and a rerun command that will not double the book. They need to know who owns the feed versus the job. They should not need to read pandas to see the broken keys.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0014. [Senior] Spoken interview

**Question.** How do you treat approved differences?

**Answer.** Only a ticketed adjustment for a named key and amount can explain a difference. I apply it and test the remainder. Free-text overrides do not close unnamed keys. The original fail stays visible with the ticket on the evidence.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0015. [Senior] Spoken interview

**Question.** How do you avoid alert fatigue?

**Answer.** I page on fail-severity official rules such as missing keys and missing files. I report tolerance residuals without paging. I review a week of alerts and fix the noisiest false page. I do not raise a tolerance so far that a missing trade hides inside it.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0016. [Senior] Spoken interview

**Question.** What is your UAT plan?

**Answer.** Rule list, severities, dirty fixtures, one full date compared with the legacy method, a demonstrated rerun, and a walkthrough of the runbook with support. Then watched production nights. UAT data should include leading zeros, nulls, and a reject, not only clean rows.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0017. [Senior] Spoken interview

**Question.** How do you document a break?

**Answer.** As-of date, rule, grain, expected, actual, difference, sample keys, proof, and whether it is explained. I name the stage where the number first changed. I state the user impact, such as official VaR delayed or a book understated. I link the code version.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0018. [Senior] Spoken interview

**Question.** What do you ask about FRTB data?

**Answer.** Which desks and products are in scope, which sensitivity grain is official, and which source is the population of record. Then I implement completeness and mapping checks. I do not invent a capital number.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0019. [Senior] Spoken interview

**Question.** How do you compare a file with a database?

**Answer.** I check the file contract and load typed values to a stage or a frame. I run the same grain in SQL against the database. I compare keys and amounts. I keep the database filter identical to the file population filter and I log that predicate.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0020. [Senior] Spoken interview

**Question.** What makes code maintainable in this role?

**Answer.** Small rule functions, typed boundaries, configuration for tolerances, tests for defects we have seen, logs with run_id, and no secrets. Another engineer can add a rule and a fixture without rewriting the loader. The exit status is computed in one place.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0021. [Senior] Spoken interview

**Question.** How do you investigate a penny break on every row?

**Answer.** I suspect type conversion before I suspect thousands of business errors. I compare a sample in Decimal from the raw text to the stored value. If the target came through float, I fix the type and rerun. I do not widen the tolerance to the worst row.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0022. [Senior] Spoken interview

**Question.** How do you investigate almost every key missing while counts match?

**Answer.** I suspect key normalization: leading zeros, spaces, case, or a surrogate id. I print repr of both sides for one key. I normalize only as the contract allows and I rerun the compare. I keep a fixture with a padded or zero-padded key.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0023. [Senior] Spoken interview

**Question.** What is your stance on sampling?

**Answer.** Sampling is for review after a full control. A control that samples ten rows and passes can miss a whole book. Official completeness and control totals use the full population or an explicit full partition.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0024. [Senior] Spoken interview

**Question.** How do you handle a schema change?

**Answer.** I fail the run, compare the file with the versioned contract, and change the reader only after the new contract is agreed. I add a fixture for the new header and keep a fixture that the old wrong header fails. I do not coerce the new column into the old name quietly.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0025. [Senior] Spoken interview

**Question.** How do you use Splunk or logs the morning after a failure?

**Answer.** Search as-of date and status fail, group by rule, read the sample keys, tie run_id to the file mtime and the package version, and compare with the prior week. Then I follow the data boundary trail. The log starts the investigation. The tables prove it.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0026. [Senior] Spoken interview

**Question.** What do you do with a recurring month-end reject?

**Answer.** I show the aged count and the business impact. I keep the official fail in place. I ask the source team to fix the extract, and I automate the evidence so the investigation is a query rather than a war room. Removing the control is not the improvement.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0027. [Senior] Spoken interview

**Question.** How do you validate a header record count?

**Answer.** I parse the header with the documented definition, count parsed data records, and compare. I decide whether rejects and trailers are inside the header count. I compare the header amount to the parsed sum using Decimal. A mismatch fails before the downstream compare.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0028. [Senior] Spoken interview

**Question.** How would you explain outer join to a non-SQL interviewer?

**Answer.** I line the two lists up on the trade id and I keep every id from both lists. Ids only on the left are missing downstream. Ids only on the right are extra downstream. Ids on both sides are where I compare the money.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0029. [Senior] Spoken interview

**Question.** What is your checklist before an official publish?

**Answer.** Required inputs arrived, schema matches, keys are unique and non-null, header ties to detail, source keys match the published population, signed amounts are within tolerance, reference mappings exist, the run is labeled official, and the exit code is 0. If any fail-severity item is open, I do not publish.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?

## Q0030. [Senior] Spoken interview

**Question.** Why is this role more than writing pandas?

**Answer.** The value is the operating control: the right grain, the evidence, the severity, the safe rerun, and the permanent test. Pandas is how I implement a compare that fits in memory. The job is to stop a bad population from becoming an official risk number and to make the next investigation short.

**Real example.** I would anchor the answer on as-of 2026-03-13, a 4-row reject of 1200.00, or a double-loaded Friday of 5,000 trades, whichever fits the question. I would finish with the exit code and the fixture I would add.

**Follow-up.** What evidence would you show on a screen if they asked you to prove it?
