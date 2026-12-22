# Practice questions (130)

Each item has an answer, a real example, and a follow-up. Say the answer before you read it.

## Q0001. [Foundation] Python

**Question.** What is a business key, and why do you keep it as a string or a tuple rather than a float?

**Answer.** A business key is the set of columns that identifies one real-world item in the feed, such as as_of_date plus trade_id. I keep identifiers as strings so leading zeros and codes survive. I use a tuple of those strings as a dictionary key when I map a trade to its notional. A float key is unsafe because binary rounding can make two equal-looking codes differ.

**Real example.** trade_id 000184221 stored as an int becomes 184221 and will not match the source. Stored as a string, the outer compare finds a true match.

**Follow-up.** When would you add book_id to the grain instead of treating it as an attribute?

## Q0002. [Foundation] Python

**Question.** Why does 0.1 + 0.2 fail an equality check, and what do you do for notional?

**Answer.** Binary floating point cannot represent most decimal fractions exactly. 0.1 + 0.2 is a value very close to 0.3, not the decimal 0.3. For notional, price, and P&L I parse the original text into Decimal and quantize with an explicit rounding mode when the contract has a scale. I do not construct Decimal from an already-rounded float.

**Real example.** Decimal('0.10') + Decimal('0.20') equals Decimal('0.30'). The same addition in float does not compare equal to 0.3.

**Follow-up.** Where is a penny tolerance still valid after you switch to Decimal?

## Q0003. [Foundation] Python

**Question.** What is the difference between a list, a tuple, a set, and a dict in a reconciliation job?

**Answer.** A list keeps order and duplicates, so I use it for the break extract. A tuple is immutable and can be a key. A set gives fast membership, so source keys minus target keys are the missing keys. A dict maps a key to a total. Sets and dicts do not preserve a business order, so I sort evidence before writing a file that a test will compare.

**Real example.** set(['T1','T2']) - set(['T2']) is {'T1'}. That is the missing-key set. It does not tell me the notional, so I look that up in a dict.

**Follow-up.** Why is a set the wrong structure for the final break file?

## Q0004. [Foundation] Python

**Question.** What does a mutable default argument do, and why does it matter in a batch process?

**Answer.** A default list or dict is created once, when the function is defined, and then reused on every call. Breaks from Monday leak into Tuesday if the process stays up. I default the argument to None and create a new list inside the function. I test two dates in one process.

**Real example.** add_break() called twice appended both dates onto the same list and the second evidence file contained Monday's keys.

**Follow-up.** Which other default types are safe: int, str, tuple, Decimal?

## Q0005. [Foundation] Python

**Question.** How do you handle a bad amount without using a bare except?

**Answer.** I catch ValueError and ArithmeticError around Decimal conversion, log the row number and trade_id, and then either reject that row under a written rule or fail the file. I chain the new error with 'from exc' so the traceback keeps the cause. A bare except also catches interrupt and hides programming bugs, so I do not use it.

**Real example.** Row 18 trade_id T-18 amount 'N/A' raises ValueError. The reject file gets that key and the official job still exits 1 if null amounts are forbidden.

**Follow-up.** When would you continue the run after a bad amount?

## Q0006. [Foundation] Python

**Question.** What belongs in logging for a data-quality job, and what must stay out?

**Answer.** Every line needs enough context to investigate: timestamp, level, run_id, as_of_date, rule_id, status, and counts. A failure line includes the break count and a small sample of keys. I keep passwords, connection strings, and unnecessary personal data out of the log. print is not an audit trail because the scheduler and Splunk need a stable format.

**Real example.** A useful line is: rule_id=R-POP-001 status=fail break_count=4 amount_difference=1200.00. A harmful line is the database URL with the password.

**Follow-up.** How would you connect this line to a Splunk search?

## Q0007. [Foundation] Python

**Question.** Why do exit codes matter to a scheduler?

**Answer.** The scheduler cannot read a paragraph of log text reliably. Exit 0 means the controls passed. Exit 1 means a data control failed or a required input was missing. A different code can mean a bad command line. If I catch an error and exit 0, the official batch looks green and an empty or partial population can publish.

**Real example.** A missing file that is logged and then ignored produced exit 0 and an empty VaR book. The fix is to exit 1 on file_missing.

**Follow-up.** What else, besides the exit code, should the operator see?

## Q0008. [Foundation] Python

**Question.** How do you pass the business date into a job, and why is date.today() risky?

**Answer.** Official jobs take --as-of-date in ISO format. The business date is the close the data belongs to, not the moment the server runs. A UTC server after 7 p.m. in New York can already be the next calendar day. Backfills must be allowed to pass an old date, and every function must use that argument rather than the clock.

**Real example.** A March backfill run in June stamped June on a subset of rows because one helper called date.today().

**Follow-up.** How do you test a backfill without waiting for that calendar date?

## Q0009. [Foundation] Python

**Question.** What is a context manager, and where do you use one in this role?

**Answer.** A context manager guarantees setup and cleanup. I use it for files, database connections, and transactions. The with block closes the file even when a parser raises. For a database load I want commit on success and rollback on failure, which a transaction context expresses cleanly.

**Real example.** with path.open(encoding='utf-8', newline='') as handle keeps the CSV reader correct and closes the handle after a bad row.

**Follow-up.** What cleanup do you still need if you are writing a partial output file?

## Q0010. [Foundation] Python

**Question.** How do you keep secrets out of the reconciliation script?

**Answer.** The script reads a connection name or a secret handle from the environment or the platform vault. It does not contain a password, and it does not log the connection URL. CI injects test credentials for a local database, not production. A review rejects a config file that has a live password.

**Real example.** A traceback that printed postgresql://user:password@host forced a credential rotation even though the data check had passed.

**Follow-up.** What can you log so an engineer can still see which database was used?

## Q0011. [Practical] Python

**Question.** How do you design a reconciliation script so another engineer can change one rule safely?

**Answer.** I separate configuration, loading, rules, evidence, and process exit. Each rule is a function that returns break rows and a status. The driver runs them in order, writes one summary, and computes the exit code from fail severities. A new rule is a new function plus a fixture. It does not require editing the file reader.

**Real example.** R-KEY-002, duplicate trade_id, can be added without changing the header parser. Its fixture has two rows with the same trade_id.

**Follow-up.** Which rule must run before an amount merge, and why?

## Q0012. [Practical] Python

**Question.** When do you use the csv module instead of pandas?

**Answer.** I use the csv module when I need to stream a large file, preserve raw text, or fail on a bad line without inferring types. I use pandas when the data fits in memory and a columnar outer merge is the clearest way to compare. For a multi-gigabyte trade file I aggregate with csv or SQL and bring only breaks into a frame.

**Real example.** A 50-million-row file was read with pandas and the worker died on memory. A streaming count and sum produced the control total in one pass.

**Follow-up.** What duplicate problem remains if you only check uniqueness inside each chunk?

## Q0013. [Practical] Python

**Question.** How do you write a function that classifies an outer-merge indicator?

**Answer.** I map both to matched_key, left_only to missing_in_target, and right_only to unexpected_in_target. Any other indicator is a programming error and raises. I do not treat left_only as a warning. On an official population it is a fail. The classifier is pure, so I unit test it without files.

**Real example.** indicator left_only for trade T-9 becomes missing_in_target. The evidence row carries the source notional and a null target notional.

**Follow-up.** Why is this classifier not enough to declare the amount break explained?

## Q0014. [Practical] Python

**Question.** How do you compare two amounts with a tolerance without hiding a missing key?

**Answer.** Tolerance applies only after the key matched. I compute difference = source - target with Decimal, and I fail when abs(difference) is greater than the configured tolerance. Missing keys are a separate rule with zero tolerance. The tolerance lives in config, is zero or positive, and is covered by tests at the boundary: equal to tolerance passes, one unit beyond fails.

**Real example.** Tolerance 0.01 passes a 0.01 residual and fails 0.02. A missing trade of 0.01 still fails the population rule.

**Follow-up.** Why can a large tolerance on a book total hide a real trade break?

## Q0015. [Advanced] Python

**Question.** How do you make a load idempotent for one as-of date?

**Answer.** Running it twice leaves one copy of that date. I delete the as-of date and insert the new rows in a single transaction, or I MERGE on the business key. I do not append. I test by running the job twice against a fixture and asserting count and sum. A scheduler retry is then safe.

**Real example.** Friday's first run loaded 5,000 rows. A retry appended another 5,000. After the fix, the second run still shows 5,000 distinct trade ids.

**Follow-up.** What do you check before rerunning a job that failed halfway?

## Q0016. [Advanced] Python

**Question.** How would you process five business dates without duplicating code?

**Answer.** The driver accepts a start date and an end date, loops over the business calendar, and calls the same function with a different as_of_date. Each date has its own run_id, evidence partition, and exit result. One date failing does not erase another date's evidence. I do not use date.today() inside the loop.

**Real example.** A backfill from 2026-03-09 through 2026-03-13 writes five summaries. March 11 fails on duplicates and the other dates still show their own status.

**Follow-up.** How do you stop a backfill from using a reference-data map that was not effective on that date?

## Q0017. [Advanced] Python

**Question.** What is the risk of catching an exception, logging 'something went wrong', and continuing?

**Answer.** You lose the row, the rule, and often the exit status. The batch looks green and the investigation starts from a rumor. I log the exception class, the run_id, and the key, and I set the run to failed if the step was required. If the policy is to quarantine, I write a reject row with the reason and I still count it against the header.

**Real example.** A disk-full error during the evidence write was swallowed. Exit code was 0 and the break file was missing.

**Follow-up.** Which exceptions would you let fail the process immediately?

## Q0018. [Foundation] pandas

**Question.** How do you read a trade CSV so trade_id keeps leading zeros and notional stays exact?

**Answer.** I pass dtype for trade_id, book_id, and currency as string, and I read notional as string too. I convert notional with Decimal after the read. I do not let pandas infer an integer id or a float amount. I set na_values explicitly so 'NA' is null and the token '0' remains zero.

**Real example.** dtype={'trade_id': 'string', 'notional': 'string'} keeps 000184221 and '1000.10' intact.

**Follow-up.** What happens to a column you forgot to list in dtype?

## Q0019. [Foundation] pandas

**Question.** What does an outer merge with indicator=True give you that an inner merge does not?

**Answer.** The indicator column tells me whether the key was in the left frame, the right frame, or both. Left-only keys are missing in the target. Right-only keys are unexpected in the target. Both is the population where amount and attribute checks belong. An inner merge silently drops the missing keys, which is how a completeness defect disappears.

**Real example.** A source-only trade T-9 appears with _merge left_only. An inner merge would have returned a frame that looked complete.

**Follow-up.** What must you prove about the key before you trust the merged amounts?

## Q0020. [Practical] pandas

**Question.** What is merge fan-out, and how do you prevent it?

**Answer.** If the join key is duplicated on either side, pandas repeats rows. Summing a measure after that merge double counts. I run a duplicate check and stop if either side is not unique at the agreed grain. I only merge after that assert. If the grain is supposed to be many-to-one, I aggregate to the key first and then merge.

**Real example.** One trade_id repeated 41 times on the source made the target amount appear 41 times in the merged sum.

**Follow-up.** How would you show the duplicate keys in the evidence file?

## Q0021. [Practical] pandas

**Question.** Why can groupby drop money, and how do you keep a null book visible?

**Answer.** Default groupby drops null keys. A null book_id and its notional vanish from the book total, so the grouped sum no longer matches the file sum. I use dropna=False, or I reject null books before grouping. I assert that the grouped sum equals the column sum.

**Real example.** A 100 notional row with a null book disappeared from the book report. The file total was 600 and the grouped total was 500.

**Follow-up.** Is a null book a valid group in an official risk run?

## Q0022. [Practical] pandas

**Question.** What is SettingWithCopy, in practical terms?

**Answer.** Chained assignment can update a temporary copy and leave the original frame unchanged, or it can warn and confuse the reader. I assign with loc on the frame I intend to write. I test that the file written to disk contains the change, not only that the notebook cell looks right.

**Real example.** df[df.currency=='USD']['notional'] = ... left the CSV at the old notional. df.loc[mask, 'notional'] = ... wrote the new value.

**Follow-up.** Why is a test on the written file stronger than a test on the in-memory object only?

## Q0023. [Advanced] pandas

**Question.** How do you reconcile a file that does not fit in memory?

**Answer.** I stream it in chunks, accumulate count and Decimal sums by book, and store seen keys in a database or a key-value store so uniqueness is global. I do not declare a chunk unique and stop. The amount compare against the mart is done in SQL once the file is loaded to staging, and I bring back only the break rows.

**Real example.** A duplicate trade_id sat in chunk 1 and chunk 9. Each chunk looked unique. A global group-by found the key.

**Follow-up.** What control total do you still compute in the first streaming pass?

## Q0024. [Advanced] pandas

**Question.** Two Series subtract to nulls even though the values match. What happened?

**Answer.** Series arithmetic aligns on the index, not on position. If the indexes are permutations of the same keys, the result is correct only when the indexes match. If they differ, you get unexpected nulls or shifted values. I merge on the business key into one frame and subtract columns there.

**Real example.** Source ordered T2, T1 and target ordered T1, T2. A positional subtract looked like a break. A keyed merge showed a zero difference.

**Follow-up.** Why is reset_index dangerous just before that subtraction?

## Q0025. [Foundation] SQL

**Question.** What is the difference between COUNT(*), COUNT(trade_id), and COUNT(DISTINCT trade_id)?

**Answer.** COUNT(*) counts rows. COUNT(trade_id) skips null trade ids. COUNT(DISTINCT trade_id) counts unique non-null keys. If the first two differ, the key is missing on some rows. If the first and third differ, the key is duplicated or null. I use all three on every official population.

**Real example.** 10,000 rows, 9,996 non-null trade ids, and 9,970 distinct trade ids means 4 null keys and a further duplicate surplus.

**Follow-up.** Why is the duplicate surplus not the same as the number of bad keys?

## Q0026. [Foundation] SQL

**Question.** Why does an inner join hide missing trades?

**Answer.** An inner join returns only keys that exist on both sides. A trade that never reached the mart disappears from the result, so the remaining rows can look consistent. I use a full outer join, NOT EXISTS, or EXCEPT for completeness, and I use the inner join only to compare amounts on matched keys.

**Real example.** Five source trades were absent from risk. The inner join returned 95 rows and the analyst said the population matched.

**Follow-up.** Where do you put the as-of predicate so a left join stays a left join?

## Q0027. [Foundation] SQL

**Question.** Why is NOT IN dangerous when the subquery can return NULL?

**Answer.** In SQL, a comparison with NULL is unknown. If any value in a NOT IN list is NULL, the predicate does not return true for the outer row, so the query can return zero missing keys. I use NOT EXISTS or EXCEPT for anti-joins. I also forbid nulls in the key with a separate rule.

**Real example.** One null trade_id in the target made NOT IN return no rows while five real source keys were missing.

**Follow-up.** How do you write the same check with NOT EXISTS?

## Q0028. [Practical] SQL

**Question.** How do you find duplicate business keys for one as-of date?

**Answer.** I filter the as-of date, group by the business key, and keep groups with COUNT(*) greater than 1. I select the key, the row count, and the sum of notional so I can see whether the duplicate also inflates money. I do this before any amount join.

**Real example.** trade_id T-77 has row_count 2 and the two notionals differ. The evidence contains both rows, not only the key.

**Follow-up.** Would HAVING COUNT(trade_id) > 1 miss a null key?

## Q0029. [Practical] SQL

**Question.** How do you compare book totals without hiding a key-level error?

**Answer.** I aggregate both sides by book and full-outer-join those aggregates. That is a fast screen for a missing book or a shifted total. It is not the proof. I still compare at trade grain because book A can be high by 50,000 and book B low by 50,000 while the firm total matches.

**Real example.** Two trades with swapped book ids left the firm sum unchanged and the book totals off by 50,000 each.

**Follow-up.** What extra column would you add to see a sign error at book level?

## Q0030. [Practical] SQL

**Question.** How do you detect a double load after a rerun?

**Answer.** I compare COUNT(*) to COUNT(DISTINCT trade_id) for that as-of date, and I compare the date's row count to the source file. A doubled count with the same distinct keys means the same trades were inserted again. I check scheduler history for two successful runs and I look at load timestamps.

**Real example.** Friday has 10,000 rows and 5,000 distinct trade ids after a retry. The source file has 5,000 rows.

**Follow-up.** What load pattern makes a second run safe?

## Q0031. [Advanced] SQL

**Question.** A left join plus a WHERE clause on the right table returns no unmatched rows. Why?

**Answer.** A failed match makes the right-side columns null. A WHERE predicate on those columns rejects the nulls, so the unmatched left rows disappear and the join behaves like an inner join. I move the right-side filter into the ON clause or into a subquery that filters the right table before the join.

**Real example.** WHERE p.as_of_date = '2026-03-13' removed the five missing trades. Putting that predicate in ON brought them back with null target measures.

**Follow-up.** How would a unit fixture lock this behavior?

## Q0032. [Advanced] SQL

**Question.** When do you use ROW_NUMBER instead of RANK for the latest trade version?

**Answer.** ROW_NUMBER assigns a unique sequence, so one row wins even when timestamps tie. RANK can keep two rows at rank 1. For a snapshot I want one current row, so I use ROW_NUMBER with a stable tie-breaker such as version number and then source row id. I test an out-of-order replay.

**Real example.** Version 2 of trade T-1 arrived before a replay of version 1. Ordering by version descending keeps version 2.

**Follow-up.** Why is arrival time alone the wrong ORDER BY?

## Q0033. [Advanced] SQL

**Question.** SUM of notional matches and the population is still wrong. How is that possible?

**Answer.** SUM skips nulls, so null amounts do not change the sum the way a count does. Offsetting errors can also cancel: one trade high, another low. Absolute sums can match while signed sums do not. I pair SUM with null checks, key-level compares, and a signed sum.

**Real example.** Five null notionals totaled 1,000 on the source screen. SUM on the target ignored them and the row counts still matched.

**Follow-up.** What third total would catch a sign flip?

## Q0034. [Foundation] Data quality

**Question.** Define completeness, accuracy, consistency, uniqueness, validity, and timeliness with one check each.

**Answer.** Completeness: every in-scope trade is present. Accuracy: notional matches the source of truth. Consistency: the finance feed and the risk feed agree on the same measure. Uniqueness: the business key occurs once. Validity: currency is an approved code. Timeliness: the file is for the requested as-of date and arrived before the cutoff.

**Real example.** A file can be complete and on time and still inaccurate if every notional is shifted by a factor of 0.98.

**Follow-up.** Which of these fails an official VaR run immediately?

## Q0035. [Foundation] Data quality

**Question.** What is a control total, and which five do you want on a trade file?

**Answer.** A control total is a number computed independently so you can detect a missing or duplicated piece. For a trade file I want the file to exist, the row count, the count of distinct keys, the signed sum of notional, and the reject count plus reject sum. The header must define whether it counts raw rows or accepted rows.

**Real example.** Header count 10,000 versus detail 9,996 is a control-total break even before I know the business cause.

**Follow-up.** Why is a hash of attributes still useful when all five totals match?

## Q0036. [Practical] Data quality

**Question.** What is the difference between a hard fail and a warning in an official risk batch?

**Answer.** A hard fail stops the official publish. I use it for a missing file, schema drift, null or duplicate keys, unexplained population gaps, and amount breaks outside tolerance. A warning is recorded and reported for residuals inside a documented tolerance or for a reasonableness band that has not yet breached policy. Official VaR does not proceed on a hard fail.

**Real example.** Penny FX noise can warn. A missing trade_id of one dollar still fails.

**Follow-up.** Who should agree the severity list before you automate it?

## Q0037. [Practical] Data quality

**Question.** What is schema drift, and where do you check it?

**Answer.** Schema drift is an unagreed change in column names, order, types, or nullability. I check it before any amount compare, at landing. A renamed notional column should fail the job, not be filled with zeros. The contract is versioned and the fixture in CI has the expected header.

**Real example.** Upstream renamed notional to notional_usd. A loose reader loaded zeros and the control total collapsed.

**Follow-up.** How do you allow a genuinely new column without a silent mapping?

## Q0038. [Practical] Data quality

**Question.** What is a reject file, and how does it participate in reconciliation?

**Answer.** A reject file holds rows that failed a rule, with the key, the reason, and the measures. It is part of the population math when the header counts raw records: header count should equal accepted plus rejected. A reject explains a break only when its keys and its sum match the gap. Hidden rejects are a defect.

**Real example.** Four rejected rows totaling 1,200.00 explain a header gap of 4 rows and 1,200.00. A fifth unexplained dollar would stay open.

**Follow-up.** Should an official run pass because the reject file explains the gap?

## Q0039. [Advanced] Data quality

**Question.** How do you age breaks, and why does aging matter?

**Answer.** Each open break keeps its business key, rule, first-seen date, and latest-seen date. A break that repeats for three days is a control or feed defect, not a new incident. I report aged breaks separately from new breaks so support does not treat a chronic null book as a surprise. Closing a break requires evidence, not a reset of the file.

**Real example.** Null book_id on the same source system appears every month-end for three months. The aged view shows it is recurring.

**Follow-up.** What metric would you show a manager: new breaks, open breaks, or both?

## Q0040. [Advanced] Data quality

**Question.** What is a data contract, and what would you put in one for the trade file?

**Answer.** A data contract is the agreed interface: file name, encoding, delimiter, columns, types, grain, population, header totals, arrival time, and what a violation does. I would state that trade_id is a string, notional is a decimal, as-of date is ISO, and a missing required file fails the official run. The contract is the source for the schema test.

**Real example.** The contract says header count includes raw records. That single sentence decides whether rejects are part of the tie-out.

**Follow-up.** How does the contract help a DevOps reviewer?

## Q0041. [Advanced] Data quality

**Question.** Explain lineage in the context of a wrong risk number.

**Answer.** Lineage is the path from the report number back to the file or source system, with the transforms in between. I record row counts and sums at landing, stage, mart, and report. The first boundary where the number changes is the place to work. Lineage stops the team from editing the report to hide an upstream reject.

**Real example.** The report was short 1,200. The mart was short 1,200. Stage was short 1,200. The landing detail matched the short number and the header did not. The defect is at landing or reject, not in the report.

**Follow-up.** What would you store so next month's investigator can see that path?

## Q0042. [Foundation] ETL and batch

**Question.** What is the difference between ETL and ELT, and where do you put controls?

**Answer.** ETL transforms data before it lands in the warehouse. ELT loads raw data first and transforms inside the platform. In both designs I put controls at the boundaries: after extract, after landing, after the transform, and on the published table the report reads. Landing controls catch a bad file before a model runs.

**Real example.** A bad trade file was transformed into a clean-looking empty position. A landing count check would have failed first.

**Follow-up.** Which style makes the raw file easier to reprocess?

## Q0043. [Foundation] ETL and batch

**Question.** What is a watermark, and how can it skip or duplicate rows?

**Answer.** A watermark is the last successfully processed high-water mark, often an update timestamp. If I advance it before the load commits, a failure skips those rows on the next run. If I do not advance it and the load appends, a retry duplicates rows. I move the watermark only after a successful commit, and the load is idempotent.

**Real example.** Twelve late trades had update timestamps before the watermark and were skipped. The source log still contained them.

**Follow-up.** How does a full as-of snapshot avoid this class of bug?

## Q0044. [Practical] ETL and batch

**Question.** What does idempotent mean for a batch reload?

**Answer.** The same inputs leave the same stored result no matter how many times the job runs. For one as-of date, the second run replaces that date rather than adding another copy. I implement it with a transaction that deletes that date and inserts, or with a merge on the business key. I test it by running twice.

**Real example.** A retry made Friday's row count 10,000 against a 5,000-row file. After the idempotent reload, the count stayed 5,000.

**Follow-up.** Why is a scheduler retry unsafe if the job is not idempotent?

## Q0045. [Practical] ETL and batch

**Question.** How do you test a full load, an incremental load, and a CDC feed differently?

**Answer.** A full as-of snapshot should match the source population for that date after one run and after two runs. An incremental load should add new keys, update changed keys, and leave untouched keys alone. CDC needs three tests: insert, update, and delete. A missed delete is a stale position that a snapshot reconcile will see and a naive insert-only check will not.

**Real example.** A cancelled trade remained in the mart because the delete event never arrived. The snapshot anti-join showed the extra key.

**Follow-up.** What is a late-arriving trade, and which date do you restate?

## Q0046. [Advanced] ETL and batch

**Question.** A job fails halfway. What do you check before you rerun it?

**Answer.** I check whether the failure was before or after commit. If each book committed separately, the date may be partial: some books present, some absent. I do not append the file again. I delete that as-of date or roll back to the previous partition, then reload once. I confirm the row count and sum against the source after the rerun.

**Real example.** Three of ten books were present and the traceback was mid-loop. A second insert would have duplicated those three books.

**Follow-up.** How does a shadow partition change this recovery?

## Q0047. [Advanced] ETL and batch

**Question.** What is a dependency failure versus a data failure?

**Answer.** A dependency failure means an upstream file or reference table is not ready. The correct status is upstream_not_ready, and the job should wait or fail, not publish zeros. A data failure means the input arrived and broke a rule. I separate those statuses so support calls the right team and so an empty success cannot pass.

**Real example.** The book reference was late. The trade job inner-joined it and published zero positions with exit 0. That is a dependency handled as a false success.

**Follow-up.** What log text would you want the sensor to emit on timeout?

## Q0048. [Foundation] Testing

**Question.** What do you unit test in a reconciliation job, and what do you leave to a nightly run?

**Answer.** I unit test parsers, tolerance boundaries, merge classification, duplicate detection, exit codes, and config validation on small fixtures. The nightly run checks the real file and the real mart. CI proves the code. Production proves today's data. A fixture that is too clean, with no spaces or leading zeros, will pass CI and fail on the first real file.

**Real example.** A fixture with trade_id '0001' and amount '0.10' protects the two defects most likely to slip past a happy-path test.

**Follow-up.** Name one test that should fail the build if someone disables a rule in production config only.

## Q0049. [Practical] Testing

**Question.** How do you structure a pytest for a missing key?

**Answer.** I build a source fixture with trades T1 and T2 and a target fixture with T1 only. I run the reconcile function and assert that the break list contains T2 as missing_in_target, that the amount difference equals T2's notional, and that the summary status is fail. I do not assert on a full log line if a status field will do. The test does not need a database if the function accepts frames.

**Real example.** Expected break: trade_id T2, class missing_in_target, source notional 10, target notional null.

**Follow-up.** How would you parametrize missing key, duplicate key, and penny difference?

## Q0050. [Practical] Testing

**Question.** What is a regression test in this job?

**Answer.** It is a fixture added after a production defect so that exact pattern cannot return unnoticed. The header-versus-reject case, the leading-zero case, and the double-load case each become a small test with the expected count and amount gaps. The test lives with the code and runs in CI.

**Real example.** After the blank book_id incident, the fixture has four bad rows and expects a count gap of 4 and an amount gap of 1200.00 scaled down to the same ratio or to those exact small numbers.

**Follow-up.** Why keep the fixture small instead of copying the 10,000-row file into git?

## Q0051. [Advanced] Testing

**Question.** A test passes in the suite and fails alone. What do you suspect?

**Answer.** Order dependence or shared state. Another test inserted rows or mutated a global dataframe. I make each test create and clean its own fixture. I avoid a module-level frame that tests mutate. I run the test file alone in CI at least for the reconciliation module.

**Real example.** test_reconcile saw rows inserted by test_load and passed. Alone, the table was empty and the expected break did not match.

**Follow-up.** How do database transactions or tmp_path help?

## Q0052. [Advanced] Testing

**Question.** How do you test that a second run does not double the data?

**Answer.** I run the load function twice on the same fixture and as-of date. I assert the row count and the sum equal the source once, and that distinct keys equal row count. If evidence is stored by run_id, I assert the report uses the latest run and does not sum both runs.

**Real example.** First run writes 10 rows. Second run still leaves 10 rows, not 20.

**Follow-up.** What additional assert catches a duplicate that preserves the sum by overwriting one row and inserting another?

## Q0053. [Foundation] Linux and CI

**Question.** A job works in your shell and fails in cron. What is the usual cause?

**Answer.** Cron has a minimal environment. It does not load your virtualenv or your PATH, and its working directory may not be the project. I set those in a wrapper script, cd to the project, activate the virtualenv, and pass the as-of date. I also capture stdout and stderr to the job log.

**Real example.** Interactive python saw pandas. Cron saw the system Python and ModuleNotFoundError, which a bare except turned into exit 0.

**Follow-up.** What does set -euo pipefail add to that wrapper?

## Q0054. [Foundation] Linux and CI

**Question.** How do you confirm a file arrived and was not still being written?

**Answer.** I check the expected name, size, owner, and mtime with ls -l. I prefer a done marker that the producer creates after the file is flushed, or an atomic rename into the inbound directory. A file whose size is still growing should not be read. I compare the parsed record count to the header after the read.

**Real example.** The job started while the copy was in progress. The published count matched the partial file, not the final file.

**Follow-up.** What evidence shows the marker was written too early?

## Q0055. [Practical] Linux and CI

**Question.** What do you look at when a write fails with 'No space left on device'?

**Answer.** I run df -h to see the full filesystem and du -sh on the inbound and log directories to see what filled it. I treat the data run as failed even if some rows loaded. I do not delete files I do not own. After space is restored, I rerun only if the load is idempotent.

**Real example.** Break-file writes filled /data. The job caught the exception and exited 0. The official report published without evidence.

**Follow-up.** What alert would you want before the batch window, not during it?

## Q0056. [Practical] Linux and CI

**Question.** What belongs in CI for this Python job?

**Answer.** Install pinned dependencies, lint, unit tests, and a contract test on a sample file with expected breaks. The pipeline fails if tests fail. It does not need the production database. Deployment happens only from a green build, and the previous package remains available for rollback.

**Real example.** A change that coerces bad currency to USD fails a fixture where currency 'US' must be rejected.

**Follow-up.** What production check does CI not replace?

## Q0057. [Advanced] Linux and CI

**Question.** How do you roll back a bad reconciliation package?

**Answer.** I deploy the previous package and rerun the affected as-of dates with the idempotent load. I confirm counts and sums against the source. I keep the bad package's evidence so the incident is explainable. Rollback is real only if the previous package is still installable and the load can replace a date safely.

**Real example.** Version 1.4 published duplicate rows. Version 1.3 plus a rerun of 2026-03-14 restored 5,000 rows.

**Follow-up.** What do you do if the bad package also changed the evidence-table schema?

## Q0058. [Advanced] Linux and CI

**Question.** What is a useful on-call alert, and what is noise?

**Answer.** A useful alert is specific: official job, as-of date, rule id, break count, run_id, and a non-zero exit. Noise is a page for every one-cent FX residual or a vague 'something went wrong'. I separate fail-severity pages from warning reports. If people mute the channel, the control has failed socially even if the code runs.

**Real example.** One missing trade was buried under 400 penny alerts. After the split, missing keys page and penny rows go to the morning report.

**Follow-up.** What alert tells you the job did not run at all?

## Q0059. [Practical] Splunk and logs

**Question.** How do you investigate a failed official run in a log tool?

**Answer.** I search the as-of date and the job name for ERROR or status=fail. I group by rule_id, open the largest break, and read the sample keys. I tie the run_id to the scheduler start and the file mtime. I compare the break count to the prior five business dates to see whether the spike began at a deploy.

**Real example.** rule_id R-POP-001 break_count=4 amount_difference=1200.00 on 2026-03-13, with no failures on the prior week, points at a new feed or code change.

**Follow-up.** What field is missing if you cannot connect the log line to the file?

## Q0060. [Advanced] Splunk and logs

**Question.** A job log says rows=0 status=pass and finished in two seconds. What do you search next?

**Answer.** I look for the expected file name and for an exception that was swallowed. A two-second success is suspicious for a large file. I check the inbound directory and the upstream extract status. The correct control is file_missing or upstream_not_ready, and the exit code should be 1. I also search whether this pattern happened on previous dates.

**Real example.** The inbound directory has no file. The extract job failed ten minutes earlier. The reconcile log has no file path because the old code skipped the check.

**Follow-up.** What dashboard tile would show a too-fast success?

## Q0061. [Foundation] Market risk

**Question.** What is VaR, in one sentence a data engineer can defend?

**Answer.** VaR is a model-based estimate of how much a book can lose over a stated horizon at a stated confidence, using a stated method such as historical simulation, a parametric approach, or Monte Carlo. I do not re-implement the model in a data check. I make sure the positions, market data, and mappings that feed it are complete and tied to their sources.

**Real example.** A historical VaR number is meaningless if desk CREDIT was dropped from the position file before the model ran.

**Follow-up.** What would you reconcile before you discuss a VaR move with a quant?

## Q0062. [Foundation] Market risk

**Question.** Why can a small missing trade matter more than its notional suggests?

**Answer.** The trade can be in a book or risk factor with high sensitivity. It can also be a sign that a whole product or desk is being filtered. I still fail official completeness on a missing in-scope key regardless of notional. Materiality can prioritize investigation. It does not make a missing official key acceptable.

**Real example.** A one-dollar option with a bad mapping is a small notional and a real sensitivity hole. A missing key rule catches it before anyone debates the dollar.

**Follow-up.** When is a penny amount difference different from a missing key?

## Q0063. [Practical] Market risk

**Question.** VaR jumped and the desk wants an explanation tonight. What do you check first?

**Answer.** I check whether the official position population changed: counts and signed notionals by book versus yesterday and versus the trade source. I look for a dropped desk, a double load, a stale price file, and a mapping change. Only after the inputs tie do I hand the remaining move to the model owner. A population break explains a VaR move before a volatility story does.

**Real example.** Book EQ-1 notional doubled because Friday was loaded twice. VaR for that book jumped with it. The fix is the reload, not a new model parameter.

**Follow-up.** What market-data date check do you run if positions tie?

## Q0064. [Practical] Market risk

**Question.** What is the difference between notional, market value, and P&L, and why do reconciliations mix them up?

**Answer.** Notional is a face or contractual amount. Market value is what the position is worth now. P&L is the change in value over a period. They can all be called amount in a sloppy extract. I reconcile each measure to the feed that owns it. I do not expect VaR or P&L to equal notional.

**Real example.** A check compared notional of 400 to daily P&L of 12 and reported a break. Both numbers were correct for their own measures.

**Follow-up.** Which finance feed would you use to tie daily P&L?

## Q0065. [Advanced] Market risk

**Question.** What data controls support an FRTB or capital extract without pretending to be the capital model?

**Answer.** I reconcile the in-scope population to the approved desk and product list, require a risk-factor mapping for every in-scope trade, and tie sensitivities back to the official positions at the agreed grain. I keep lineage from the trade source to the sensitivity file. A silent drop of a desk fails the official extract. I leave the capital formula to the risk team.

**Real example.** Three desks disappeared from the sensitivity file after a scope-table edit. Positions still had their trades. The capital extract should have failed completeness.

**Follow-up.** What is the difference between an indicative sensitivity run and an official one, in control terms?

## Q0066. [Advanced] Market risk

**Question.** How can a sign error pass an absolute notional check and still corrupt risk?

**Answer.** Absolute sums ignore direction. A short shown as a long can leave ABS(notional) unchanged and still flip P&L and some sensitivities. I reconcile signed quantity and signed notional by book. I include one short and one long in the fixture so a sign change fails CI.

**Real example.** Trade T-8 quantity is -10 on the source and +10 on the target. Absolute notional matches. The desk's short is shown as a long.

**Follow-up.** Would a hash of the absolute value have caught this?

## Q0067. [Practical] Automation design

**Question.** Walk through the modules of a nightly trade reconciliation job.

**Answer.** Config and argument parsing, then input existence and schema, then typed load, then key rules, then control totals, then the downstream compare, then evidence writes, then one summary log line and an exit code. Each rule returns rows and a status. The driver does not know the internals of the rule. Official mode fails closed. Indicative mode can warn and must label itself.

**Real example.** The driver runs R-FILE-001 before it reads columns. A missing file never reaches the merge.

**Follow-up.** Which step is the first one you would skip for a 50-million-row file, and what replaces it?

## Q0068. [Practical] Automation design

**Question.** How do you turn a manual Excel tie-out into an automated control without losing the analyst's trust?

**Answer.** I run the new check beside the spreadsheet for several business dates and show that every Excel break appears in the evidence, plus the breaks Excel missed. I use the same grain and the same population definition. When the results match, the spreadsheet becomes a viewer of the evidence extract, not the system of record. I keep the analyst's exception list as approved adjustments with tickets.

**Real example.** For five dates the Python missing-key list matched the spreadsheet and also found leading-zero false breaks the spreadsheet had been ignoring.

**Follow-up.** What would make you keep the manual check a little longer?

## Q0069. [Advanced] Automation design

**Question.** How do you decide which recurring manual investigation to automate first?

**Answer.** I rank the last month of breaks by frequency, time spent, and whether they can block an official number. I automate the highest combination first, usually file presence, key completeness, and notional by book. I leave rare attribute checks for a second release and I say that clearly. Each automated rule removes a repeatable investigation rather than producing a new dashboard nobody opens.

**Real example.** Null book_id consumed a person every month-end. That rule went in the first release. A rare free-text comment check stayed manual.

**Follow-up.** How do you measure that the automation worked?

## Q0070. [Advanced] Automation design

**Question.** What evidence must an analyst be able to use without reading the code?

**Answer.** A summary with one row per rule: status, expected, actual, difference. A detail file with one row per broken key, including source value, target value, and break class. The as-of date, run_id, and code version on every summary. A reject total that can be added back to the accepted total. The analyst should not need to rerun pandas to see the four missing trades.

**Real example.** The summary says R-POP-001 fail, expected 10000, actual 9996, difference 4. The detail lists the four trade ids and their notionals.

**Follow-up.** What is wrong with a log line that only says 'missing keys exist'?

## Q0071. [Foundation] Production support

**Question.** What is in the first five lines of a runbook for this job?

**Answer.** The job name and whether it is official, the schedule, the as-of parameter, the success and failure signals, and the first three checks: file present, log tail, break summary. Then who owns the feed and how to rerun safely. A runbook that says 'call the developer' is not done.

**Real example.** Success is exit 0 and failed_rules=0. Failure is exit 1. The first command is the log search by as-of date.

**Follow-up.** What rerun instruction is dangerous if the load appends?

## Q0072. [Practical] Production support

**Question.** How do you separate a code defect, a feed defect, and an environment defect?

**Answer.** A code defect reproduces on a fixture, such as a left join destroyed by a WHERE clause. A feed defect is visible in the raw file, such as a blank book_id or a renamed column. An environment defect depends on the host, such as cron's Python, a full disk, or a permission on the evidence directory. I classify the incident before I change code.

**Real example.** The same package ran in the shell and failed in cron with ModuleNotFoundError. That is environment, not a reconcile bug.

**Follow-up.** Which class is a stale FX file?

## Q0073. [Advanced] Production support

**Question.** Describe UAT for a new official control.

**Answer.** I bring the rule list, severities, fixtures, and one full business date tied to the legacy check. I demonstrate exit codes, a safe rerun, and a fail that blocks a publish in UAT. Support walks the runbook. We use production-shaped masked data, not a three-row toy, for that final date. The first production nights are watched and compared with the legacy check.

**Real example.** UAT caught a positional shift because the sample file included the new column. A three-row toy file had not.

**Follow-up.** What evidence do you keep from UAT for the production change record?

## Q0074. [Advanced] Production support

**Question.** A break is explained by an approved adjustment. How do you close it without hiding the next one?

**Answer.** The adjustment register has a ticket, an approver, a key, an amount, and an as-of date. I apply it to that key only and recompute the remainder. A zero remainder can be marked explained and still appears on the evidence with the ticket id. A different key or a leftover amount stays open. A free-text 'known issue' cannot close an unnamed key.

**Real example.** Ticket TCK-44 covers trade T-2 for 10.00. The observed gap is 10.00. The rule is explained. A second missing trade is not covered by that ticket.

**Follow-up.** What if the adjustment is 100.00 and the break is 10.00?

## Q0075. [Practical] Python

**Question.** How do you use argparse in this job?

**Answer.** I require --as-of-date and parse it with date.fromisoformat so ambiguous dates fail immediately. I accept --tolerance as text and convert it to Decimal. I fail if tolerance is negative. Optional flags select official or indicative mode. The parser is the boundary that turns operator input into typed values.

**Real example.** python -m trade_recon --as-of-date 2026-03-13 --tolerance 0.01 starts one official date. A value of 03/13/2026 is rejected if the type expects ISO.

**Follow-up.** Why is a default as-of date of today dangerous in a backfill tool?

## Q0076. [Practical] Python

**Question.** What is a generator, and why would you use one while reading a file?

**Answer.** A generator yields one row at a time and keeps its place, so I can count and sum a file without a second full copy in memory. I use it between the CSV reader and the aggregator. I do not need a generator for a small fixture in a unit test, where a list is easier to assert on.

**Real example.** A generator function reads DictReader rows and yields parsed keys. The driver updates totals and never stores all rows.

**Follow-up.** What can you not do with a generator that you can do with a list?

## Q0077. [Advanced] Python

**Question.** When would you use a database instead of a dict for key totals?

**Answer.** When the key set is larger than comfortable memory, when another job must query the evidence, or when I need a constraint such as a unique key. A dict is fine for a control total by book. A staging table is better for a full trade population that I will join to the mart in SQL.

**Real example.** Book totals fit in a dict of a few thousand keys. The trade-level anti-join runs in SQL after the load.

**Follow-up.** What transaction behavior do you lose if you only keep a dict?

## Q0078. [Foundation] pandas

**Question.** What does duplicated(keep=False) show that keep='first' hides?

**Answer.** keep='first' marks only the later copies, so the first row of a duplicate group looks clean. keep=False marks every row that shares a duplicated key. Investigators need every copy, because the two notionals may differ and the first row is not automatically the right one.

**Real example.** Trade T-4 appears twice with notionals 10 and 12. keep=False returns both rows. The evidence shows the conflict.

**Follow-up.** Why do you sort that extract before writing it?

## Q0079. [Advanced] pandas

**Question.** A CSV has two columns named notional. What should the job do?

**Answer.** It should fail the schema check. pandas will mangle or hide one of them, and reading 'the' notional becomes ambiguous. I reject duplicate column names before any sum. If the business truly sends two measures, the contract must rename them to notional_local and notional_usd.

**Real example.** A file with headers trade_id,notional,notional loaded the partial amount and the control was short by half.

**Follow-up.** How is this different from an extra unknown column?

## Q0080. [Practical] SQL

**Question.** How do you tie a reject file back to a header break?

**Answer.** I sum reject rows and count them for the same as-of date. I add accepted count to reject count and compare to the header count, using the header's definition. I do the same for notional. If both tie, the gap is explained by rejects. If the header counts only accepted rows, I do not add rejects again. The definition comes first.

**Real example.** Header 10000, accepted 9996, rejects 4, reject notional 1200.00, amount gap 1200.00. The arithmetic closes.

**Follow-up.** What if the reject file still contains yesterday's rows?

## Q0081. [Advanced] SQL

**Question.** Write the logic for keys in source but not in target without using NOT IN.

**Answer.** I select source rows for the as-of date where NOT EXISTS a target row with the same as-of date and trade_id. Alternatively I use EXCEPT on the key. NOT EXISTS keeps the row-level amount available. EXCEPT returns distinct keys and can hide duplicate extras, so I still run a duplicate query.

**Real example.** NOT EXISTS returns trade T-9 with its source notional. The target has no row for T-9 on that date.

**Follow-up.** How would you extend it to show the source book_id on the evidence?

## Q0082. [Practical] Data quality

**Question.** What is referential integrity in a trade-to-risk flow?

**Answer.** Every book_id, currency, product, and risk-factor code on a trade exists in the reference data effective on that as-of date. A missing book is not just a bad attribute. An inner join to the book table can drop the trade and shrink VaR. I check orphans with an anti-join and I fail the official run if any in-scope orphan exists.

**Real example.** Forty SWAP_OPT trades had no mapping row after a reference release. The position table still had them and the sensitivity table did not.

**Follow-up.** Why must the reference row be effective on the as-of date, not merely present?

## Q0083. [Advanced] Data quality

**Question.** How do you detect an offsetting error that leaves the grand total unchanged?

**Answer.** I compare at a finer grain: book, product, and trade. I also compare hashes or attributes, not only sums. Offsetting breaks show up as one group high and another low by the same amount, or as two key mismatches with opposite differences. A single firm-level number cannot see them.

**Real example.** Book A was +50,000 and book B was -50,000. The firm total matched. The book-level outer join showed both differences.

**Follow-up.** What attribute change can leave every amount total unchanged?

## Q0084. [Practical] ETL and batch

**Question.** What is the difference between a snapshot feed and a delta feed?

**Answer.** A snapshot contains the full population for the as-of date. A delta contains only changes. I reconcile a snapshot directly to the published table. For a delta I apply the changes in version order and then reconcile the resulting snapshot. Comparing a delta file to a full table produces false missing keys.

**Real example.** A delta with 3 changed trades was compared to a 100-row snapshot and showed 97 false misses. The 3 changed keys matched on amount.

**Follow-up.** How do you test a delete that is represented in a delta?

## Q0085. [Advanced] ETL and batch

**Question.** What is a slowly changing dimension, and what defect do you test for?

**Answer.** An SCD keeps history of reference attributes. Type 1 overwrites. Type 2 adds a new version and closes the old one. The defect I test for is two current rows, overlapping effective dates, or a future version applied early. For official as-of positions I often prefer a snapshot by date because it is simpler to reconcile than SCD2.

**Real example.** Trade T-2 had two rows with is_current Y. The position builder summed both and the notional was high by the old version.

**Follow-up.** When is a daily snapshot easier to reconcile than SCD2?

## Q0086. [Practical] Testing

**Question.** What boundary values do you test for a tolerance of 0.01?

**Answer.** I test a difference of 0, 0.01, and 0.02 using Decimal. Zero and 0.01 pass. 0.02 fails. I also test a negative difference of -0.02 and a missing key, which must fail even if its amount is 0.01. I test a negative configured tolerance as a config error.

**Real example.** Decimal('0.01') is inside tolerance. Decimal('0.02') is a break. A missing trade of Decimal('0.01') is still a population fail.

**Follow-up.** Why do you avoid building those Decimals from binary floats?

## Q0087. [Foundation] Testing

**Question.** What is the difference between a data control failure and a test failure?

**Answer.** A data control failure means today's file or table broke a business rule. A test failure means the code does not implement the rule you specified. Both matter. CI catches test failures before production. The nightly job catches data control failures. I do not 'fix' a test by loosening it when production data is wrong.

**Real example.** The fixture expected a fail for a duplicate key. Someone changed the test to expect a pass so CI would go green. That is a test defect and a control defect.

**Follow-up.** How do you keep fixtures from drifting away from the contract?

## Q0088. [Practical] Linux and CI

**Question.** What file permissions does the scheduler user need, and what should you not do?

**Answer.** Read on the inbound file, write on the log and evidence directories, and execute on the wrapper and the virtualenv. If the user cannot read the file, I ask for a group grant. I do not chmod 777 a feed that may contain sensitive positions. I compare the interactive user with the cron user when the same script works for only one of them.

**Real example.** Mode 750 on the evidence directory excluded the scheduler user. The load succeeded and the evidence write failed.

**Follow-up.** How do you see the owner and mode?

## Q0089. [Foundation] Splunk and logs

**Question.** What makes a log line searchable the next morning?

**Answer.** Stable field names, a unique run_id, the as-of date, the rule id, and numeric counts. I avoid free-text-only messages. I keep the format the same across rules so one search groups them. I include the job name so two reconciliations do not mix.

**Real example.** status=fail rule_id=R-AMT-004 break_count=12 can be aggregated. 'bad data' cannot.

**Follow-up.** Which of those fields would you chart over seven days?

## Q0090. [Practical] Market risk

**Question.** What is a risk factor, and what control do you attach to it?

**Answer.** A risk factor is a market item that can move a position's value, such as an equity price, a rate curve, or a volatility. The control is that every in-scope trade maps to the factors the spec requires, and that those factors exist in the market-data set for the as-of date. An unmapped trade is an exception, not a silent drop.

**Real example.** SWAP_OPT trades remained in positions and disappeared from sensitivities because the factor map lost that product.

**Follow-up.** What is a stale risk factor in data terms?

## Q0091. [Foundation] Market risk

**Question.** What is an official run versus an indicative run?

**Answer.** An official run is allowed to feed a number people rely on, including a risk report or a capital process. It fails closed. An indicative run is a preview. It can warn and continue, and every output must be labeled indicative so it cannot be copied into the official store by accident.

**Real example.** A preview file with run_type=INDICATIVE was written into the official table. The publisher should have rejected it.

**Follow-up.** Which rules, if any, would you relax on an indicative run?

## Q0092. [Foundation] Automation design

**Question.** What is the grain of a check, and why do you say it first?

**Answer.** The grain is the key at which the check is true or false, such as file, as-of date plus trade_id, or as-of date plus book. Saying it first stops me from comparing a trade file to a netted position with the wrong key. It also tells me whether duplicates are defects.

**Real example.** Trade grain showed 500 keys. Position grain showed 120 keys after netting. Both amounts tied by book. A trade-level anti-join would have been the wrong test for the position table.

**Follow-up.** Give a check whose grain is the file rather than the row.

## Q0093. [Practical] Production support

**Question.** What do you bring to a bridge call with engineering and the desk?

**Answer.** The as-of date, run_id, package version, first failing rule, break count, amount difference, and a handful of keys. I say whether the population published. I separate what is proven from what is still a hypothesis. I ask who will rerun, and I state whether the rerun is idempotent. I do not open with a model theory.

**Real example.** Proven: four rejects, blank book_id, notional 1200.00, stage short by the same amount. Not yet proven: whether those trades are in the official population by policy.

**Follow-up.** What do you refuse to promise on that call?

## Q0094. [Advanced] Python

**Question.** How do you hash a row, and what can a hash miss or over-flag?

**Answer.** I concatenate the contracted fields with a delimiter that cannot appear in the fields, or I hash a canonical JSON object with sorted keys, using UTF-8. I include attributes that amounts ignore, such as currency. A hash will not tell me which field changed, so I use it as a screen and then compare fields for the mismatched keys. A hash of raw bytes will over-flag a harmless line-ending change.

**Real example.** Currency changed from USD to US and the amount hash still matched when currency was excluded. Adding currency to the canonical fields flagged trade T-4.

**Follow-up.** Why do you normalize timestamps and decimals before hashing?

## Q0095. [Practical] pandas

**Question.** How do you stop pandas from treating the token NA and the number 0 as the same kind of missing?

**Answer.** I set na_values to the tokens that mean missing, such as empty string, NA, and N/A, and I do not include 0. I keep the default behavior only if I have read the pandas version's default null list, because tokens like NULL can be coerced. After the read I assert that a known zero survived and a known NA became null.

**Real example.** Three 'NA' amounts became zeros in a custom reader and the sum dropped by 300 while the row count stayed the same. A controlled na_values list makes them null and the null-amount rule fires.

**Follow-up.** Which test fixture locks this down?

## Q0096. [Foundation] SQL

**Question.** What does COALESCE do in a full outer reconciliation query?

**Answer.** COALESCE returns the first non-null expression. In a full outer join I use it to show the business key from whichever side has it, and to treat a missing sum as zero when I want a numeric difference. I do not coalesce a missing key into a fake id. I use it so a right-only row still displays its trade_id.

**Real example.** A target-only trade has a null source trade_id. COALESCE(source.trade_id, target.trade_id) shows the target id on the evidence.

**Follow-up.** When is coalescing a missing amount to zero misleading?

## Q0097. [Foundation] Data quality

**Question.** What is the population definition, and where does it bite you?

**Answer.** The population is the set of rows that are supposed to be in the compare, after documented filters such as desk, status, and as-of date. If source includes cancelled trades and target correctly excludes them, the filter must be in the check. If the filter is not in the spec, the missing rows are a defect. I log the predicate with the evidence.

**Real example.** 100 cancelled trades totaling 60,000 explained the gap only because the spec said they were out of scope. The same numbers were a defect under a spec that included them.

**Follow-up.** How do you show the predicate on a break summary?

## Q0098. [Foundation] ETL and batch

**Question.** What is a staging table for, from a tester's point of view?

**Answer.** Staging holds the file after technical parsing and before business transforms. It is the best place to prove header totals, types, and rejects before reference-data joins can drop rows. If staging already disagrees with the file, I do not debug the mart.

**Real example.** The header matched staging counts and the mart was short. The loss happened in the reference join, not in the file transfer.

**Follow-up.** What should staging preserve that a conformed table might overwrite?

## Q0099. [Advanced] Testing

**Question.** How do you test a schema-drift failure without a production file?

**Answer.** I commit a one-row CSV with the wrong header, such as notional_usd instead of notional. The test expects a schema failure and exit code 1, and it expects no output rows published. I also keep a one-row happy-path file with the contracted header. Both tests are tiny and explicit.

**Real example.** The bad fixture has columns trade_id,notional_usd. The schema rule returns fail and the publisher is not called.

**Follow-up.** How do you test an extra unexpected column if the contract forbids it?

## Q0100. [Foundation] Linux and CI

**Question.** How do you see whether the last command failed?

**Answer.** I look at the exit status. In a shell that is echo $?. Zero is success and non-zero is failure. In the scheduler I read the task status, and I still confirm the process exit because a wrapper can hide it. I align the Python sys.exit value with that status.

**Real example.** A wrapper without set -e ran the Python job, ignored exit 1, and then ran a cleanup command that exited 0. The scheduler showed success.

**Follow-up.** How does set -e change that wrapper?

## Q0101. [Practical] Market risk

**Question.** What is backtesting, and how can bad data make it noisy?

**Answer.** Backtesting compares a risk estimate with the P&L that actually occurred. If positions are missing or P&L is signed wrong, the comparison says something about the data, not about the model. I would reconcile positions and P&L before I let a backtest breach become a model conclusion.

**Real example.** A sign error flipped P&L for one book. The backtest showed a breach. The position notional absolute value still tied.

**Follow-up.** Which two feeds do you tie before discussing a breach?

## Q0102. [Practical] Automation design

**Question.** Where do you store tolerances, paths, and severities?

**Answer.** In configuration that is reviewed, not in a magic number inside a function. The config names the rule, the grain, the severity, and the tolerance. Code reads it. A change to a tolerance is visible in review. Secrets are not in that same file if the file is widely readable. I validate that tolerance is not negative at startup.

**Real example.** tolerance=-1 made every row fail and someone disabled the rule. Startup validation would have rejected the config.

**Follow-up.** Why is a code change still required for a brand-new rule?

## Q0103. [Foundation] Production support

**Question.** What is fail closed?

**Answer.** Fail closed means that when the control cannot prove the data is good, the official output does not publish. A missing file, a crashed check, or an unexplained key gap stops the batch. Fail open would publish anyway and page someone later. For official risk numbers I choose fail closed.

**Real example.** Exit 0 after an empty file is fail open. Exit 1 and no publish is fail closed.

**Follow-up.** When is fail open acceptable?

## Q0104. [Foundation] Python

**Question.** What is the difference between == and is?

**Answer.** is tests whether two names point at the same object. == tests equality. I use is only for None. I use == or Decimal comparison for amounts. Two equal strings or Decimals can fail an is test and still be the correct business value.

**Real example.** Decimal('1.00') == Decimal('1.0') can be true while is is false. The amount check should use equality and scale, not identity.

**Follow-up.** Why is x == None discouraged?

## Q0105. [Practical] pandas

**Question.** How do you compare attributes such as currency after the keys match?

**Answer.** On the matched rows I normalize case and trim, then I select rows where source currency differs from target currency. Those are attribute breaks even if notional matches. I do not include them in the amount tolerance. I write the source value and the target value on the evidence.

**Real example.** Trade T-4 notional matches and currency is USD versus US. The amount rule passes and the attribute rule fails.

**Follow-up.** Would an upper-case normalization hide a real difference between USD and US?

## Q0106. [Practical] SQL

**Question.** How do you find a book that exists on only one side?

**Answer.** I aggregate both sides by book_id for the as-of date and full-outer-join them. A null on the source aggregate means the book is only in the target. A null on the target aggregate means the book is only in the source. I also show the sums so a present book with a different total is on the same report.

**Real example.** CREDIT books sum to 300,000 on the source aggregate and are absent on the target aggregate.

**Follow-up.** What filter could have removed CREDIT before this query?

## Q0107. [Practical] Data quality

**Question.** What is reasonableness, and how do you avoid using it as a substitute for reconciliation?

**Answer.** Reasonableness asks whether a move is plausible, such as a book notional changing by more than a band versus yesterday. It catches surprises after the tie-out. It does not prove the number matches the source. A reasonable-looking total can still be the wrong population. I run reconciliation first and reasonableness second.

**Real example.** A book doubled and the band flagged it. The source file had also doubled because of a retry. The tie-out to the file, not the band, named the defect.

**Follow-up.** When would a breach of a band be a pass with a comment?

## Q0108. [Practical] ETL and batch

**Question.** What is a shadow partition or table swap, and why is it safer?

**Answer.** I load the new as-of data into a shadow partition that consumers do not read. I run controls there. Only after the rules pass do I swap it into the published name. A failed load never becomes visible. A partial publish cannot escape halfway through the checks.

**Real example.** A swap at 01:10 before the control failed at 01:12 let consumers read 40 of 100 rows. The fix is to swap after the pass.

**Follow-up.** What do consumers read if the new partition fails its controls?

## Q0109. [Practical] Testing

**Question.** How do you test exit codes?

**Answer.** I invoke the main function with a fixture path and an as-of date and assert the return code, or I use subprocess on a tiny file and assert returncode. One test expects 0 on a clean file. One expects 1 on a missing key. One expects 1 on a missing path. I do not only assert on printed text.

**Real example.** subprocess return code 1 and a summary status of fail for a file that lacks trade T2.

**Follow-up.** Why assert the code even if the log text looks right?

## Q0110. [Advanced] Linux and CI

**Question.** What is pinned dependency, and why does a data job care about pandas versions?

**Answer.** A pin fixes the version you tested, in requirements or a lock file. pandas can change default null tokens, dtype inference, and merge behavior between versions. A floating install on the server can make a check pass in CI and behave differently next month. I pin and I rebuild the virtualenv from that pin.

**Real example.** An unpinned pandas upgrade started treating a new token as null and dropped rows that the prior version kept.

**Follow-up.** What belongs in CI to prove the pin is what production uses?

## Q0111. [Practical] Splunk and logs

**Question.** How would you count failures by rule for the last five business days?

**Answer.** I search the job's sourcetype for status=fail over the date range, then count by as_of_date and rule_id. I look for a rule that is suddenly non-zero after a deploy, and for a rule that is non-zero every day. The first is a regression. The second is a chronic feed issue that needs a product fix or a clearer severity.

**Real example.** R-KEY-001 is zero all week and then 4 on 2026-03-13. That is a new incident. R-AMT-FX is about 400 every day. That is alert fatigue.

**Follow-up.** Which of those two should page a human?

## Q0112. [Advanced] Market risk

**Question.** How do you explain FRTB data needs in an interview without reciting a regulation?

**Answer.** FRTB is the market-risk capital framework. Whatever approach the firm uses, the data going into capital must be complete and traceable: in-scope positions, sensitivities, and eligible risk factors. My work is the control layer: no silent desk drops, no unmapped products, and a lineage from the official trade source to the extract. I would not quote a capital charge.

**Real example.** A scope-table change removed three desks from the sensitivity file and left positions untouched. I would fail that official extract.

**Follow-up.** What question would you ask the risk team before coding the scope check?

## Q0113. [Advanced] Automation design

**Question.** How do you keep an automated check from becoming a black box?

**Answer.** I keep rules named and separate, I store expected and actual values, and I log the population predicate and the code version. A person can rerun one rule for one key. The design document lists severity. Tests show the examples. If the only way to understand a break is to read a 2,000-line script, the automation has failed the support test.

**Real example.** An analyst filters dq_break for one trade_id and sees source 25, target null, rule R-POP-001, version 1.8.

**Follow-up.** What comment in code is still worth writing?

## Q0114. [Practical] Production support

**Question.** How do you handle a partial file copy?

**Answer.** I do not publish it. I confirm the producer finished, preferably with a marker written after flush, and I reload the full file with an idempotent as-of replace. I check the parsed count against the header. I ask the producer to use an atomic rename so consumers never see a growing file.

**Real example.** File size changed after the job started. The published count matched the early size. The final file had the remaining rows.

**Follow-up.** What control would catch a truncated last line?

## Q0115. [Practical] Python

**Question.** How do you structure packages so pytest can import the job without running it?

**Answer.** The load and reconcile functions live in importable modules. The CLI is behind a main function called from if __name__ == '__main__'. Importing the module must not parse arguments or open production paths. Tests call the functions with tmp paths and fixtures.

**Real example.** pytest imports recon.py and runs test_recon.py. The nightly job runs python -m trade_recon. Importing does not exit the process.

**Follow-up.** What side effect at import time would break that?

## Q0116. [Advanced] pandas

**Question.** When is apply the wrong tool?

**Answer.** apply that calls a Python function per row is slow and hides simple arithmetic. I use vectorized string operations for trims and SQL or groupby for aggregations. I use a Python loop or apply when I must call Decimal on each value, and I say why. For large data I push the work to the database.

**Real example.** A row-wise apply over ten million rows took longer than the batch window. A SQL sum grouped by book finished in time.

**Follow-up.** What is a fair use of apply in a small break extract?

## Q0117. [Advanced] SQL

**Question.** How do you reconcile a parent trade to child schedule rows?

**Answer.** I define the parent grain and the child grain. I check every parent has at least one child if that is the rule, and I check the sum of child amounts equals the parent amount. I do not expect the row counts to match. I fail parents with no children and parents whose children do not tie.

**Real example.** Trade T-3 has four schedule rows. Their notionals sum to the parent notional. A fifth parent with no children fails.

**Follow-up.** What duplicate defect can still hide inside one child set?

## Q0118. [Advanced] Data quality

**Question.** How do you version a correction so two official runs cannot disagree?

**Answer.** One as-of date has one official run_id. A correction creates a new run that supersedes the old one. Consumers read the latest official run, or the swap replaces the published partition. Evidence keeps both run_ids so the change is auditable. I never leave two runs flagged official.

**Real example.** Run A and run B were both official and trade T-1 differed. The publisher now marks B as official and A as superseded.

**Follow-up.** What should the report show if someone queries without the official filter?

## Q0119. [Advanced] ETL and batch

**Question.** How do you test late arriving data?

**Answer.** I build a fixture where Friday's trade arrives on Monday with Friday's as-of date. If the spec says restate Friday, I expect Monday's job to trigger a Friday reload and Friday's mart to include the trade. If the spec says book it Monday, I expect Friday to stay unchanged and Monday to carry the late item with a late flag. The test locks the chosen rule.

**Real example.** A late file dated 2026-05-15 arrived on 2026-05-18. Friday remained short until the restatement job ran.

**Follow-up.** What watermark bug can drop this trade even after you code restatement?

## Q0120. [Advanced] Testing

**Question.** How do you test reference data that is effective-dated?

**Answer.** I create a map row effective tomorrow and a map row effective today. I run the job for today and assert it uses today's book. I run it for tomorrow and assert it uses tomorrow's book. I include a backfill of an old as-of date so a 'max version' shortcut fails the test.

**Real example.** A future desk remap was applied today because the code selected the max version. The fixture's effective_date is 2026-08-06 and the as-of is 2026-08-05.

**Follow-up.** Why is this a production incident if the amounts still tie at firm level?

## Q0121. [Practical] Linux and CI

**Question.** What is a done file or marker, and what bug do you test?

**Answer.** A marker tells the consumer the producer finished. The producer must write the data file, flush it, and only then create the marker. I test a marker whose timestamp is earlier than the final write, and a file whose last row is truncated. The consumer should reject that pair rather than load it.

**Real example.** The .done file existed and the last CSV row had the wrong column count. The job should fail the file.

**Follow-up.** Why is atomic rename another way to solve the same problem?

## Q0122. [Practical] Market risk

**Question.** What is P&L attribution in one sentence, and where does data quality show up?

**Answer.** P&L attribution splits the day's P&L into causes such as market moves, new trades, and amendments. It becomes noise if the new-trade population is wrong or if yesterday's official positions were duplicated. I reconcile the starting positions, the ending positions, and the new-trade file before I treat an attribution residual as a model issue.

**Real example.** A double-loaded book showed a false 'new trade' P&L equal to the whole book. The position count, not the pricing library, explained it.

**Follow-up.** Which three populations would you tie for that story?

## Q0123. [Foundation] Automation design

**Question.** What is an evidence table, and which columns do you want?

**Answer.** It is the system-of-record output of the check. I store run_id, as_of_date, rule_id, break_class, business key, source_value, target_value, difference, status, and code version. Detail rows hold broken keys. Summary rows hold totals. Analysts query this table instead of rerunning the script.

**Real example.** One row: run 8f2, date 2026-03-13, rule R-POP-001, trade T-9, source 300, target null, difference 300, status fail.

**Follow-up.** Why store code version on the row?

## Q0124. [Advanced] Production support

**Question.** How do you review a week of breaks and propose one improvement?

**Answer.** I group the week's failed rules by rule_id and by source system. I separate new, aged, and explained. I pick the item with the most repeat manual time that also affects official numbers. I propose either a feed fix or a sharper control, and I keep the fail severity if the underlying data is still wrong. I show the before and after count the next week.

**Real example.** Null book_id occurred on three month-ends. The improvement is a source-system mandatory field plus the landing fail that already exists. The control stays until the feed is clean.

**Follow-up.** What improvement would you reject even if it reduced alerts?

## Q0125. [Advanced] Python

**Question.** How do you retry a database read safely and a database write differently?

**Answer.** A read can retry with a short backoff when the error is a timeout or a dropped connection. A write retries only if the write is idempotent or protected by a transaction that rolled back. I do not blindly retry an insert that may have committed. I log each attempt with the run_id and I cap the attempts.

**Real example.** A timeout after a committed insert, followed by a blind retry, duplicated the as-of date. The safe retry is a merge or a delete-and-insert in one transaction.

**Follow-up.** How do you know whether the first write committed?

## Q0126. [Foundation] pandas

**Question.** What is the difference between NA and an empty string after read_csv?

**Answer.** NA means missing. An empty string is a present value that may fail a domain or a trim rule. I decide the tokens that become NA. If I leave empty strings as empty strings, a uniqueness check can treat them as a real key. I make the choice explicit and test it.

**Real example.** book_id '' should fail a mandatory-field rule. book_id 0 might be a real code and must not be turned into NA by accident.

**Follow-up.** How do you show both cases in one fixture?

## Q0127. [Foundation] SQL

**Question.** What is the grain of GROUP BY book_id, and what row disappears?

**Answer.** The result grain is one row per book_id. Trades are summed away. A null book disappears unless the engine keeps it and you ask for it. You cannot recover a missing trade from the grouped result. I use the grouped result as a screen and the trade-level query as the evidence.

**Real example.** A grouped book report tied while trade T-9 inside that book was swapped with another trade of the same amount.

**Follow-up.** How do you keep the trade evidence query cheap if the table is huge?

## Q0128. [Foundation] Data quality

**Question.** What is conformed data?

**Answer.** Conformed data uses the same codes and meanings across systems: the same book id, the same currency code, the same as-of date. A conformance step trims, cases, and maps codes before the compare. If I skip it, I report false breaks. If I coerce unknown codes to a default, I hide real ones.

**Real example.** USD with a trailing space failed to join to USD. Trimming both sides is conformance. Mapping 'US' to USD without a rule is not.

**Follow-up.** Where do you document the mapping from US to USD if the business wants it?

## Q0129. [Practical] Automation design

**Question.** How do you report rule results so a manager can read them?

**Answer.** One line per rule: name in words, status, expected, actual, difference, and whether the batch is blocked. I lead with failed official rules. I keep passed rules available but not in the page. I avoid a 40-column extract as the only summary. The detail is one click or one query away for the failed rule.

**Real example.** R-POP-001 Completeness FAIL expected 10000 actual 9996 difference 4. Batch blocked.

**Follow-up.** What number would you show beside it for amount?

## Q0130. [Foundation] Production support

**Question.** What questions do you ask before writing any code for a new control?

**Answer.** What is the population and the grain? What is the source of truth? What is a fail versus a warning? What should happen on a missing file? Who consumes the output, and is it official? What tolerance, if any, is approved? What does a rerun mean? Those answers become the contract and the tests.

**Real example.** The answer 'compare the two files' is not enough. I need the key, the measure, the date, and the severity.

**Follow-up.** Which of those answers changes the exit code?
