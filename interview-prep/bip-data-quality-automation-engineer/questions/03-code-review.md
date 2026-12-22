# Practice questions (40)

Each item has an answer, a real example, and a follow-up. Say the answer before you read it.

## Q0001. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: except: (bare except)?

**Answer.** The defect is specific: It catches everything, including interrupts, and it hid a ModuleNotFoundError in cron so the job exited 0. The fix is: Catch the specific error, log the run_id and key, and exit 1 for a required step. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on bare except with the production symptom and the replacement code. The pattern to retire is except:.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0002. [Advanced] Code review

**Question.** How do you prove the fix for 'bare except' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Catch the specific error, log the run_id and key, and exit 1 for a required step. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for bare except uses a handful of rows and an expected status. The bug it locks is: It catches everything, including interrupts, and it hid a ModuleNotFoundError in cron so the job exited 0.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0003. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: def collect(breaks=[]): (mutable default)?

**Answer.** The defect is specific: Monday's breaks appeared in Tuesday's file because the list was created once. The fix is: Default breaks to None and create a new list inside the function. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on mutable default with the production symptom and the replacement code. The pattern to retire is def collect(breaks=[]):.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0004. [Advanced] Code review

**Question.** How do you prove the fix for 'mutable default' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Default breaks to None and create a new list inside the function. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for mutable default uses a handful of rows and an expected status. The bug it locks is: Monday's breaks appeared in Tuesday's file because the list was created once.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0005. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: notional = float(text) (float money)?

**Answer.** The defect is specific: 0.10 and 0.20 no longer tie to 0.30 at equality. The fix is: Parse with Decimal(text) at the boundary. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on float money with the production symptom and the replacement code. The pattern to retire is notional = float(text).

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0006. [Advanced] Code review

**Question.** How do you prove the fix for 'float money' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Parse with Decimal(text) at the boundary. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for float money uses a handful of rows and an expected status. The bug it locks is: 0.10 and 0.20 no longer tie to 0.30 at equality.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0007. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: if value == None: (identity none)?

**Answer.** The defect is specific: It works for None and also invites a custom object to compare equal to None. The fix is: Use if value is None. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on identity none with the production symptom and the replacement code. The pattern to retire is if value == None:.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0008. [Advanced] Code review

**Question.** How do you prove the fix for 'identity none' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Use if value is None. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for identity none uses a handful of rows and an expected status. The bug it locks is: It works for None and also invites a custom object to compare equal to None.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0009. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: f"SELECT * FROM t WHERE id = '{trade_id}'" (f-string sql)?

**Answer.** The defect is specific: A trade_id containing a quote changes the SQL. It is also how credentials leak into logs when the statement is printed. The fix is: Use a parameter placeholder and bind trade_id. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on f-string sql with the production symptom and the replacement code. The pattern to retire is f"SELECT * FROM t WHERE id = '{trade_id}'".

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0010. [Advanced] Code review

**Question.** How do you prove the fix for 'f-string sql' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Use a parameter placeholder and bind trade_id. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for f-string sql uses a handful of rows and an expected status. The bug it locks is: A trade_id containing a quote changes the SQL. It is also how credentials leak into logs when the statement is printed.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0011. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: as_of = date.today() (today in backfill)?

**Answer.** The defect is specific: A March rerun executed in June stamped June on the rows. The fix is: Use the --as-of-date argument in every function. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on today in backfill with the production symptom and the replacement code. The pattern to retire is as_of = date.today().

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0012. [Advanced] Code review

**Question.** How do you prove the fix for 'today in backfill' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Use the --as-of-date argument in every function. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for today in backfill uses a handful of rows and an expected status. The bug it locks is: A March rerun executed in June stamped June on the rows.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0013. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: except Exception: logger.error('failed') (swallowed exit)?

**Answer.** The defect is specific: The scheduler saw success because the process continued and exited 0. The fix is: Log and then sys.exit(1), or re-raise. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on swallowed exit with the production symptom and the replacement code. The pattern to retire is except Exception: logger.error('failed').

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0014. [Advanced] Code review

**Question.** How do you prove the fix for 'swallowed exit' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Log and then sys.exit(1), or re-raise. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for swallowed exit uses a handful of rows and an expected status. The bug it locks is: The scheduler saw success because the process continued and exited 0.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0015. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: print('bad row') (print audit)?

**Answer.** The defect is specific: The message has no run_id, no key, and may not be captured. The fix is: Use logging with run_id, as_of_date, rule_id, and the key. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on print audit with the production symptom and the replacement code. The pattern to retire is print('bad row').

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0016. [Advanced] Code review

**Question.** How do you prove the fix for 'print audit' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Use logging with run_id, as_of_date, rule_id, and the key. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for print audit uses a handful of rows and an expected status. The bug it locks is: The message has no run_id, no key, and may not be captured.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0017. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: pd.read_csv(path) (inferred int)?

**Answer.** The defect is specific: trade_id 000184221 became 184221. The fix is: Pass dtype string for identifier columns. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on inferred int with the production symptom and the replacement code. The pattern to retire is pd.read_csv(path).

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0018. [Advanced] Code review

**Question.** How do you prove the fix for 'inferred int' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Pass dtype string for identifier columns. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for inferred int uses a handful of rows and an expected status. The bug it locks is: trade_id 000184221 became 184221.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0019. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: source.merge(target, on='trade_id') (inner only)?

**Answer.** The defect is specific: The default inner merge drops missing trades. The fix is: Use how='outer' and indicator=True, after a uniqueness check. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on inner only with the production symptom and the replacement code. The pattern to retire is source.merge(target, on='trade_id').

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0020. [Advanced] Code review

**Question.** How do you prove the fix for 'inner only' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Use how='outer' and indicator=True, after a uniqueness check. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for inner only uses a handful of rows and an expected status. The bug it locks is: The default inner merge drops missing trades.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0021. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: df.groupby('book_id').notional.sum() (groupby dropna)?

**Answer.** The defect is specific: A null book and its money disappeared, so the groups no longer tie to the file. The fix is: Reject null books or group with dropna=False and assert the sums tie. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on groupby dropna with the production symptom and the replacement code. The pattern to retire is df.groupby('book_id').notional.sum().

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0022. [Advanced] Code review

**Question.** How do you prove the fix for 'groupby dropna' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Reject null books or group with dropna=False and assert the sums tie. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for groupby dropna uses a handful of rows and an expected status. The bug it locks is: A null book and its money disappeared, so the groups no longer tie to the file.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0023. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: df[df.c=='USD']['notional'] = 1 (chained assign)?

**Answer.** The defect is specific: The written file kept the old notional. The fix is: Assign with df.loc[mask, 'notional'] = 1. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on chained assign with the production symptom and the replacement code. The pattern to retire is df[df.c=='USD']['notional'] = 1.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0024. [Advanced] Code review

**Question.** How do you prove the fix for 'chained assign' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Assign with df.loc[mask, 'notional'] = 1. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for chained assign uses a handful of rows and an expected status. The bug it locks is: The written file kept the old notional.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0025. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: WHERE id NOT IN (SELECT id FROM target) (not in null)?

**Answer.** The defect is specific: A single NULL in target made the query return no missing keys. The fix is: Use NOT EXISTS. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on not in null with the production symptom and the replacement code. The pattern to retire is WHERE id NOT IN (SELECT id FROM target).

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0026. [Advanced] Code review

**Question.** How do you prove the fix for 'not in null' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Use NOT EXISTS. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for not in null uses a handful of rows and an expected status. The bug it locks is: A single NULL in target made the query return no missing keys.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0027. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: LEFT JOIN t ON a.id=b.id WHERE b.as_of = :d (where on right)?

**Answer.** The defect is specific: The WHERE clause removed unmatched source rows. The fix is: Move b.as_of = :d into the ON clause. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on where on right with the production symptom and the replacement code. The pattern to retire is LEFT JOIN t ON a.id=b.id WHERE b.as_of = :d.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0028. [Advanced] Code review

**Question.** How do you prove the fix for 'where on right' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Move b.as_of = :d into the ON clause. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for where on right uses a handful of rows and an expected status. The bug it locks is: The WHERE clause removed unmatched source rows.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0029. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: INSERT INTO mart SELECT * FROM stage (append reload)?

**Answer.** The defect is specific: A retry doubled Friday. The fix is: DELETE the as-of date and insert in one transaction. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on append reload with the production symptom and the replacement code. The pattern to retire is INSERT INTO mart SELECT * FROM stage.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0030. [Advanced] Code review

**Question.** How do you prove the fix for 'append reload' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: DELETE the as-of date and insert in one transaction. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for append reload uses a handful of rows and an expected status. The bug it locks is: A retry doubled Friday.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0031. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: on_bad_lines='skip' (skip bad lines)?

**Answer.** The defect is specific: A shifted row disappeared and the job still passed. The fix is: Fail the file on a bad line, or write an explicit reject and fail official mode. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on skip bad lines with the production symptom and the replacement code. The pattern to retire is on_bad_lines='skip'.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0032. [Advanced] Code review

**Question.** How do you prove the fix for 'skip bad lines' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Fail the file on a bad line, or write an explicit reject and fail official mode. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for skip bad lines uses a handful of rows and an expected status. The bug it locks is: A shifted row disappeared and the job still passed.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0033. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: amount = 0 if text == 'NA' else Decimal(text) (zero for na)?

**Answer.** The defect is specific: Unknown money became a real zero and the sum looked short without a null count. The fix is: Treat NA as null and fail the null-amount rule. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on zero for na with the production symptom and the replacement code. The pattern to retire is amount = 0 if text == 'NA' else Decimal(text).

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0034. [Advanced] Code review

**Question.** How do you prove the fix for 'zero for na' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Treat NA as null and fail the null-amount rule. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for zero for na uses a handful of rows and an expected status. The bug it locks is: Unknown money became a real zero and the sum looked short without a null count.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0035. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: if abs(total_diff) <= 1000: pass (tolerance on missing)?

**Answer.** The defect is specific: A missing 500 trade hid inside the total tolerance. The fix is: Apply tolerance only to matched keys. Fail missing keys separately. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on tolerance on missing with the production symptom and the replacement code. The pattern to retire is if abs(total_diff) <= 1000: pass.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0036. [Advanced] Code review

**Question.** How do you prove the fix for 'tolerance on missing' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Apply tolerance only to matched keys. Fail missing keys separately. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for tolerance on missing uses a handful of rows and an expected status. The bug it locks is: A missing 500 trade hid inside the total tolerance.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0037. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: write_rejects(); return (exit after reject)?

**Answer.** The defect is specific: Rejects were written and the process still returned success. The fix is: If official mode forbids rejects, exit 1 after writing them. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on exit after reject with the production symptom and the replacement code. The pattern to retire is write_rejects(); return.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0038. [Advanced] Code review

**Question.** How do you prove the fix for 'exit after reject' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: If official mode forbids rejects, exit 1 after writing them. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for exit after reject uses a handful of rows and an expected status. The bug it locks is: Rejects were written and the process still returned success.

**Follow-up.** What would a false sense of safety look like in that test?

## Q0039. [Practical] Code review

**Question.** What is wrong with this pattern in a data-quality job: cache['frame'] = df (cache without date)?

**Answer.** The defect is specific: Today's file was compared with yesterday's cached frame. The fix is: Key the cache by as-of date and file checksum, or do not cache. I would add a regression test that fails on the old behavior and passes on the new behavior. I would also check whether production already published a bad as-of date that needs an idempotent reload.

**Real example.** In review I would comment on cache without date with the production symptom and the replacement code. The pattern to retire is cache['frame'] = df.

**Follow-up.** Is this a code defect, a feed defect, or an environment defect?

## Q0040. [Advanced] Code review

**Question.** How do you prove the fix for 'cache without date' with a test rather than with a screenshot?

**Answer.** I encode the smallest fixture that triggers the bug. The assertion checks the business outcome, not only that an exception type changed. For this defect, the outcome is: Key the cache by as-of date and file checksum, or do not cache. The test runs in CI on every change. A screenshot of one manual run does not protect the next edit.

**Real example.** The fixture for cache without date uses a handful of rows and an expected status. The bug it locks is: Today's file was compared with yesterday's cached frame.

**Follow-up.** What would a false sense of safety look like in that test?
