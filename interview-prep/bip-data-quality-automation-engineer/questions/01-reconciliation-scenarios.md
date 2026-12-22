# Practice questions (784)

Each item has an answer, a real example, and a follow-up. Say the answer before you read it.

## Q0001. [Scenario] Reconciliation

**Question.** On 2026-03-13 the blank book_id case has header count 10000 and detail or target count 9996. Header amount is 2500000.50 and the compared amount is 2498800.50. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 4 (header 10000 minus compared count 9996). The amount difference is 1200.00 (header 2500000.50 minus compared amount 2498800.50). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case blank book_id: Four new trades have a blank book_id and were written to the reject file. Their notional is 1200.00. I would put count difference 4 and amount difference 1200.00 on the break summary for as-of 2026-03-13.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0002. [Scenario] Reconciliation

**Question.** For the blank book_id incident on 2026-03-13, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Four new trades have a blank book_id and were written to the reject file. Their notional is 1200.00. The proof I require is: Reject file row count is 4 and the reject notional sums to 1200.00. Stage matches the 9996 accepted rows. I tie that evidence to the count difference of 4 and the amount difference of 1200.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for blank book_id: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0003. [Practical] Automation

**Question.** What permanent control do you add after the blank book_id incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Add a landing rule that fails an official run when book_id is null, and show accepted plus rejected against the header. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-13 numbers at a small scale: count gap 4 and amount gap 1200.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled blank book_id uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Four new trades have a blank book_id and were written to the reject file. Their notional is 1200.00.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0004. [Scenario] Production support

**Question.** Support calls you about blank book_id on as-of 2026-03-13. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-13 and not a shifted server date. I reproduce the count gap of 4 and the amount gap of 1200.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Four new trades have a blank book_id and were written to the reject file. Their notional is 1200.00.

**Real example.** In the ticket I would write the proof line: Reject file row count is 4 and the reject notional sums to 1200.00. Stage matches the 9996 accepted rows. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0005. [Practical] SQL

**Question.** For the blank book_id case on 2026-03-13, what is the first SQL you run, and what result would confirm the count gap of 4?

**Answer.** I filter both sides to as_of_date 2026-03-13 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 4 and the amount gap is 1200.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Four new trades have a blank book_id and were written to the reject file. Their notional is 1200.00.

**Real example.** A confirming result for blank book_id matches this proof: Reject file row count is 4 and the reject notional sums to 1200.00. Stage matches the 9996 accepted rows.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0006. [Practical] pandas

**Question.** How do you implement the blank book_id check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 4 and amount difference 1200.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Four new trades have a blank book_id and were written to the reject file. Their notional is 1200.00.

**Real example.** On a tiny fixture for blank book_id, the expected evidence difference is count 4 and amount 1200.00. Prevention to encode beside the test: Add a landing rule that fails an official run when book_id is null, and show accepted plus rejected against the header.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0007. [Senior] Market risk and controls

**Question.** The desk asks whether the blank book_id issue on 2026-03-13 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 4 or the amount gap of 1200.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Four new trades have a blank book_id and were written to the reject file. Their notional is 1200.00.

**Real example.** Evidence I would put on the bridge call for blank book_id: Reject file row count is 4 and the reject notional sums to 1200.00. Stage matches the 9996 accepted rows. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0008. [Scenario] Reconciliation

**Question.** On 2026-03-14 the retry append case has header count 5000 and detail or target count 10000. Header amount is 800000.00 and the compared amount is 1600000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -5000 (header 5000 minus compared count 10000). The amount difference is -800000.00 (header 800000.00 minus compared amount 1600000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case retry append: The scheduler retried a successful load. The second run inserted Friday again. I would put count difference -5000 and amount difference -800000.00 on the break summary for as-of 2026-03-14.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0009. [Scenario] Reconciliation

**Question.** For the retry append incident on 2026-03-14, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The scheduler retried a successful load. The second run inserted Friday again. The proof I require is: COUNT(*) is 10000 and COUNT(DISTINCT trade_id) is 5000 for that as-of date. The scheduler history shows two successful runs. I tie that evidence to the count difference of -5000 and the amount difference of -800000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for retry append: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0010. [Practical] Automation

**Question.** What permanent control do you add after the retry append incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Make the load idempotent: delete that as-of date and insert in one transaction. Test by running the job twice. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-14 numbers at a small scale: count gap -5000 and amount gap -800000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled retry append uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The scheduler retried a successful load. The second run inserted Friday again.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0011. [Scenario] Production support

**Question.** Support calls you about retry append on as-of 2026-03-14. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-14 and not a shifted server date. I reproduce the count gap of -5000 and the amount gap of -800000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The scheduler retried a successful load. The second run inserted Friday again.

**Real example.** In the ticket I would write the proof line: COUNT(*) is 10000 and COUNT(DISTINCT trade_id) is 5000 for that as-of date. The scheduler history shows two successful runs. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0012. [Practical] SQL

**Question.** For the retry append case on 2026-03-14, what is the first SQL you run, and what result would confirm the count gap of -5000?

**Answer.** I filter both sides to as_of_date 2026-03-14 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -5000 and the amount gap is -800000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The scheduler retried a successful load. The second run inserted Friday again.

**Real example.** A confirming result for retry append matches this proof: COUNT(*) is 10000 and COUNT(DISTINCT trade_id) is 5000 for that as-of date. The scheduler history shows two successful runs.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0013. [Practical] pandas

**Question.** How do you implement the retry append check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -5000 and amount difference -800000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The scheduler retried a successful load. The second run inserted Friday again.

**Real example.** On a tiny fixture for retry append, the expected evidence difference is count -5000 and amount -800000.00. Prevention to encode beside the test: Make the load idempotent: delete that as-of date and insert in one transaction. Test by running the job twice.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0014. [Senior] Market risk and controls

**Question.** The desk asks whether the retry append issue on 2026-03-14 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -5000 or the amount gap of -800000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The scheduler retried a successful load. The second run inserted Friday again.

**Real example.** Evidence I would put on the bridge call for retry append: COUNT(*) is 10000 and COUNT(DISTINCT trade_id) is 5000 for that as-of date. The scheduler history shows two successful runs. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0015. [Scenario] Reconciliation

**Question.** On 2026-03-17 the missing file case has header count 8200 and detail or target count 0. Header amount is 910000.00 and the compared amount is 0. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 8200 (header 8200 minus compared count 0). The amount difference is 910000.00 (header 910000.00 minus compared amount 0). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case missing file: The extract job failed and no file arrived. The reconciliation treated an empty folder as a valid empty population. I would put count difference 8200 and amount difference 910000.00 on the break summary for as-of 2026-03-17.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0016. [Scenario] Reconciliation

**Question.** For the missing file incident on 2026-03-17, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The extract job failed and no file arrived. The reconciliation treated an empty folder as a valid empty population. The proof I require is: The inbound directory has no trades_20260317.csv. The log finished in under two seconds with rows=0. I tie that evidence to the count difference of 8200 and the amount difference of 910000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for missing file: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0017. [Practical] Automation

**Question.** What permanent control do you add after the missing file incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: A required-file rule must fail before any pass status. The sensor should time out as a failure. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-17 numbers at a small scale: count gap 8200 and amount gap 910000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled missing file uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The extract job failed and no file arrived. The reconciliation treated an empty folder as a valid empty population.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0018. [Scenario] Production support

**Question.** Support calls you about missing file on as-of 2026-03-17. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-17 and not a shifted server date. I reproduce the count gap of 8200 and the amount gap of 910000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The extract job failed and no file arrived. The reconciliation treated an empty folder as a valid empty population.

**Real example.** In the ticket I would write the proof line: The inbound directory has no trades_20260317.csv. The log finished in under two seconds with rows=0. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0019. [Practical] SQL

**Question.** For the missing file case on 2026-03-17, what is the first SQL you run, and what result would confirm the count gap of 8200?

**Answer.** I filter both sides to as_of_date 2026-03-17 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 8200 and the amount gap is 910000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The extract job failed and no file arrived. The reconciliation treated an empty folder as a valid empty population.

**Real example.** A confirming result for missing file matches this proof: The inbound directory has no trades_20260317.csv. The log finished in under two seconds with rows=0.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0020. [Practical] pandas

**Question.** How do you implement the missing file check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 8200 and amount difference 910000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The extract job failed and no file arrived. The reconciliation treated an empty folder as a valid empty population.

**Real example.** On a tiny fixture for missing file, the expected evidence difference is count 8200 and amount 910000.00. Prevention to encode beside the test: A required-file rule must fail before any pass status. The sensor should time out as a failure.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0021. [Senior] Market risk and controls

**Question.** The desk asks whether the missing file issue on 2026-03-17 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 8200 or the amount gap of 910000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The extract job failed and no file arrived. The reconciliation treated an empty folder as a valid empty population.

**Real example.** Evidence I would put on the bridge call for missing file: The inbound directory has no trades_20260317.csv. The log finished in under two seconds with rows=0. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0022. [Scenario] Reconciliation

**Question.** On 2026-03-18 the leading zeros case has header count 1200 and detail or target count 1200. Header amount is 450000.00 and the compared amount is 450000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1200 minus compared count 1200). The amount difference is 0.00 (header 450000.00 minus compared amount 450000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case leading zeros: Counts and amounts match, but almost every key looks missing because one side dropped leading zeros. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-03-18.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0023. [Scenario] Reconciliation

**Question.** For the leading zeros incident on 2026-03-18, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Counts and amounts match, but almost every key looks missing because one side dropped leading zeros. The proof I require is: Source trade_id 000184221 became 184221 after a CSV read inferred an integer. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for leading zeros: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0024. [Practical] Automation

**Question.** What permanent control do you add after the leading zeros incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Force trade_id to string at read time. Add a fixture whose key has leading zeros. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-18 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled leading zeros uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Counts and amounts match, but almost every key looks missing because one side dropped leading zeros.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0025. [Scenario] Production support

**Question.** Support calls you about leading zeros on as-of 2026-03-18. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-18 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Counts and amounts match, but almost every key looks missing because one side dropped leading zeros.

**Real example.** In the ticket I would write the proof line: Source trade_id 000184221 became 184221 after a CSV read inferred an integer. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0026. [Practical] SQL

**Question.** For the leading zeros case on 2026-03-18, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-03-18 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Counts and amounts match, but almost every key looks missing because one side dropped leading zeros.

**Real example.** A confirming result for leading zeros matches this proof: Source trade_id 000184221 became 184221 after a CSV read inferred an integer.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0027. [Practical] pandas

**Question.** How do you implement the leading zeros check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Counts and amounts match, but almost every key looks missing because one side dropped leading zeros.

**Real example.** On a tiny fixture for leading zeros, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Force trade_id to string at read time. Add a fixture whose key has leading zeros.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0028. [Senior] Market risk and controls

**Question.** The desk asks whether the leading zeros issue on 2026-03-18 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Counts and amounts match, but almost every key looks missing because one side dropped leading zeros.

**Real example.** Evidence I would put on the bridge call for leading zeros: Source trade_id 000184221 became 184221 after a CSV read inferred an integer. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0029. [Scenario] Reconciliation

**Question.** On 2026-03-19 the float pennies case has header count 10000 and detail or target count 10000. Header amount is 1000000.00 and the compared amount is 1000004.83. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 10000 minus compared count 10000). The amount difference is -4.83 (header 1000000.00 minus compared amount 1000004.83). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case float pennies: Every matched row is off by a fraction of a cent. The target loader parsed notional through float. I would put count difference 0 and amount difference -4.83 on the break summary for as-of 2026-03-19.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0030. [Scenario] Reconciliation

**Question.** For the float pennies incident on 2026-03-19, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Every matched row is off by a fraction of a cent. The target loader parsed notional through float. The proof I require is: A sample row source 0.10 plus 0.20 is 0.30 in Decimal and 0.30000000000000004 in float. I tie that evidence to the count difference of 0 and the amount difference of -4.83. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for float pennies: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0031. [Practical] Automation

**Question.** What permanent control do you add after the float pennies incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Store DECIMAL in the database and parse with Decimal in Python. Keep the tolerance at one cent only for true rounding. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-19 numbers at a small scale: count gap 0 and amount gap -4.83. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled float pennies uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Every matched row is off by a fraction of a cent. The target loader parsed notional through float.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0032. [Scenario] Production support

**Question.** Support calls you about float pennies on as-of 2026-03-19. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-19 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of -4.83 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Every matched row is off by a fraction of a cent. The target loader parsed notional through float.

**Real example.** In the ticket I would write the proof line: A sample row source 0.10 plus 0.20 is 0.30 in Decimal and 0.30000000000000004 in float. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0033. [Practical] SQL

**Question.** For the float pennies case on 2026-03-19, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-03-19 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is -4.83. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Every matched row is off by a fraction of a cent. The target loader parsed notional through float.

**Real example.** A confirming result for float pennies matches this proof: A sample row source 0.10 plus 0.20 is 0.30 in Decimal and 0.30000000000000004 in float.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0034. [Practical] pandas

**Question.** How do you implement the float pennies check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference -4.83. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Every matched row is off by a fraction of a cent. The target loader parsed notional through float.

**Real example.** On a tiny fixture for float pennies, the expected evidence difference is count 0 and amount -4.83. Prevention to encode beside the test: Store DECIMAL in the database and parse with Decimal in Python. Keep the tolerance at one cent only for true rounding.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0035. [Senior] Market risk and controls

**Question.** The desk asks whether the float pennies issue on 2026-03-19 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of -4.83 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Every matched row is off by a fraction of a cent. The target loader parsed notional through float.

**Real example.** Evidence I would put on the bridge call for float pennies: A sample row source 0.10 plus 0.20 is 0.30 in Decimal and 0.30000000000000004 in float. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0036. [Scenario] Reconciliation

**Question.** On 2026-03-20 the sign flip case has header count 640 and detail or target count 640. Header amount is 2200000.00 and the compared amount is -2200000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 640 minus compared count 640). The amount difference is 4400000.00 (header 2200000.00 minus compared amount -2200000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case sign flip: Absolute notionals match. Signed notionals are exact negatives because sells were multiplied by the wrong sign. I would put count difference 0 and amount difference 4400000.00 on the break summary for as-of 2026-03-20.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0037. [Scenario] Reconciliation

**Question.** For the sign flip incident on 2026-03-20, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Absolute notionals match. Signed notionals are exact negatives because sells were multiplied by the wrong sign. The proof I require is: SUM(notional) by book is the negative of the finance feed. SUM(ABS(notional)) matches. I tie that evidence to the count difference of 0 and the amount difference of 4400000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for sign flip: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0038. [Practical] Automation

**Question.** What permanent control do you add after the sign flip incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reconcile signed sums. Add a test with one buy and one sell. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-20 numbers at a small scale: count gap 0 and amount gap 4400000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled sign flip uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Absolute notionals match. Signed notionals are exact negatives because sells were multiplied by the wrong sign.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0039. [Scenario] Production support

**Question.** Support calls you about sign flip on as-of 2026-03-20. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-20 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 4400000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Absolute notionals match. Signed notionals are exact negatives because sells were multiplied by the wrong sign.

**Real example.** In the ticket I would write the proof line: SUM(notional) by book is the negative of the finance feed. SUM(ABS(notional)) matches. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0040. [Practical] SQL

**Question.** For the sign flip case on 2026-03-20, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-03-20 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 4400000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Absolute notionals match. Signed notionals are exact negatives because sells were multiplied by the wrong sign.

**Real example.** A confirming result for sign flip matches this proof: SUM(notional) by book is the negative of the finance feed. SUM(ABS(notional)) matches.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0041. [Practical] pandas

**Question.** How do you implement the sign flip check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 4400000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Absolute notionals match. Signed notionals are exact negatives because sells were multiplied by the wrong sign.

**Real example.** On a tiny fixture for sign flip, the expected evidence difference is count 0 and amount 4400000.00. Prevention to encode beside the test: Reconcile signed sums. Add a test with one buy and one sell.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0042. [Senior] Market risk and controls

**Question.** The desk asks whether the sign flip issue on 2026-03-20 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 4400000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Absolute notionals match. Signed notionals are exact negatives because sells were multiplied by the wrong sign.

**Real example.** Evidence I would put on the bridge call for sign flip: SUM(notional) by book is the negative of the finance feed. SUM(ABS(notional)) matches. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0043. [Scenario] Reconciliation

**Question.** On 2026-03-21 the mixed currency case has header count 300 and detail or target count 300. Header amount is 1500000.00 and the compared amount is 1500000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 300 minus compared count 300). The amount difference is 0.00 (header 1500000.00 minus compared amount 1500000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case mixed currency: The job summed EUR and USD notionals into one total without conversion, so the control total is not a real exposure. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-03-21.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0044. [Scenario] Reconciliation

**Question.** For the mixed currency incident on 2026-03-21, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The job summed EUR and USD notionals into one total without conversion, so the control total is not a real exposure. The proof I require is: Book EU-1 has 1,000,000 EUR and book US-1 has 500,000 USD. The report shows one number, 1,500,000. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for mixed currency: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0045. [Practical] Automation

**Question.** What permanent control do you add after the mixed currency incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Split control totals by currency or convert with the approved FX rate and keep the rate on the evidence row. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-21 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled mixed currency uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The job summed EUR and USD notionals into one total without conversion, so the control total is not a real exposure.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0046. [Scenario] Production support

**Question.** Support calls you about mixed currency on as-of 2026-03-21. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-21 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The job summed EUR and USD notionals into one total without conversion, so the control total is not a real exposure.

**Real example.** In the ticket I would write the proof line: Book EU-1 has 1,000,000 EUR and book US-1 has 500,000 USD. The report shows one number, 1,500,000. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0047. [Practical] SQL

**Question.** For the mixed currency case on 2026-03-21, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-03-21 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The job summed EUR and USD notionals into one total without conversion, so the control total is not a real exposure.

**Real example.** A confirming result for mixed currency matches this proof: Book EU-1 has 1,000,000 EUR and book US-1 has 500,000 USD. The report shows one number, 1,500,000.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0048. [Practical] pandas

**Question.** How do you implement the mixed currency check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The job summed EUR and USD notionals into one total without conversion, so the control total is not a real exposure.

**Real example.** On a tiny fixture for mixed currency, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Split control totals by currency or convert with the approved FX rate and keep the rate on the evidence row.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0049. [Senior] Market risk and controls

**Question.** The desk asks whether the mixed currency issue on 2026-03-21 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The job summed EUR and USD notionals into one total without conversion, so the control total is not a real exposure.

**Real example.** Evidence I would put on the bridge call for mixed currency: Book EU-1 has 1,000,000 EUR and book US-1 has 500,000 USD. The report shows one number, 1,500,000. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0050. [Scenario] Reconciliation

**Question.** On 2026-03-24 the cancelled excluded by spec case has header count 4000 and detail or target count 3900. Header amount is 700000.00 and the compared amount is 640000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 100 (header 4000 minus compared count 3900). The amount difference is 60000.00 (header 700000.00 minus compared amount 640000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case cancelled excluded by spec: 100 cancelled trades with notional 60000.00 are in the source and correctly absent from risk. The spec excludes cancelled trades. I would put count difference 100 and amount difference 60000.00 on the break summary for as-of 2026-03-24.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0051. [Scenario] Reconciliation

**Question.** For the cancelled excluded by spec incident on 2026-03-24, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: 100 cancelled trades with notional 60000.00 are in the source and correctly absent from risk. The spec excludes cancelled trades. The proof I require is: A filter status='CANCELLED' returns 100 rows and sum 60000.00, which equals the gap. I tie that evidence to the count difference of 100 and the amount difference of 60000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for cancelled excluded by spec: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0052. [Practical] Automation

**Question.** What permanent control do you add after the cancelled excluded by spec incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Code the population filter in the check and in the test. Do not call a specified exclusion an unexplained break. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-24 numbers at a small scale: count gap 100 and amount gap 60000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled cancelled excluded by spec uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: 100 cancelled trades with notional 60000.00 are in the source and correctly absent from risk. The spec excludes cancelled trades.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0053. [Scenario] Production support

**Question.** Support calls you about cancelled excluded by spec on as-of 2026-03-24. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-24 and not a shifted server date. I reproduce the count gap of 100 and the amount gap of 60000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: 100 cancelled trades with notional 60000.00 are in the source and correctly absent from risk. The spec excludes cancelled trades.

**Real example.** In the ticket I would write the proof line: A filter status='CANCELLED' returns 100 rows and sum 60000.00, which equals the gap. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0054. [Practical] SQL

**Question.** For the cancelled excluded by spec case on 2026-03-24, what is the first SQL you run, and what result would confirm the count gap of 100?

**Answer.** I filter both sides to as_of_date 2026-03-24 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 100 and the amount gap is 60000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: 100 cancelled trades with notional 60000.00 are in the source and correctly absent from risk. The spec excludes cancelled trades.

**Real example.** A confirming result for cancelled excluded by spec matches this proof: A filter status='CANCELLED' returns 100 rows and sum 60000.00, which equals the gap.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0055. [Practical] pandas

**Question.** How do you implement the cancelled excluded by spec check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 100 and amount difference 60000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: 100 cancelled trades with notional 60000.00 are in the source and correctly absent from risk. The spec excludes cancelled trades.

**Real example.** On a tiny fixture for cancelled excluded by spec, the expected evidence difference is count 100 and amount 60000.00. Prevention to encode beside the test: Code the population filter in the check and in the test. Do not call a specified exclusion an unexplained break.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0056. [Senior] Market risk and controls

**Question.** The desk asks whether the cancelled excluded by spec issue on 2026-03-24 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 100 or the amount gap of 60000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: 100 cancelled trades with notional 60000.00 are in the source and correctly absent from risk. The spec excludes cancelled trades.

**Real example.** Evidence I would put on the bridge call for cancelled excluded by spec: A filter status='CANCELLED' returns 100 rows and sum 60000.00, which equals the gap. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0057. [Scenario] Reconciliation

**Question.** On 2026-03-25 the cancelled dropped in error case has header count 4000 and detail or target count 3900. Header amount is 700000.00 and the compared amount is 640000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 100 (header 4000 minus compared count 3900). The amount difference is 60000.00 (header 700000.00 minus compared amount 640000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case cancelled dropped in error: The same counts as an exclusion case, but the spec says cancelled trades stay in official risk until the next day. They were dropped. I would put count difference 100 and amount difference 60000.00 on the break summary for as-of 2026-03-25.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0058. [Scenario] Reconciliation

**Question.** For the cancelled dropped in error incident on 2026-03-25, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The same counts as an exclusion case, but the spec says cancelled trades stay in official risk until the next day. They were dropped. The proof I require is: The interface spec says include status CANCELLED on the as-of snapshot. The mart filter removed them. I tie that evidence to the count difference of 100 and the amount difference of 60000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for cancelled dropped in error: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0059. [Practical] Automation

**Question.** What permanent control do you add after the cancelled dropped in error incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Fail the official run. Remove the unauthorized filter and add a test that a cancelled trade remains in the population. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-25 numbers at a small scale: count gap 100 and amount gap 60000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled cancelled dropped in error uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The same counts as an exclusion case, but the spec says cancelled trades stay in official risk until the next day. They were dropped.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0060. [Scenario] Production support

**Question.** Support calls you about cancelled dropped in error on as-of 2026-03-25. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-25 and not a shifted server date. I reproduce the count gap of 100 and the amount gap of 60000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The same counts as an exclusion case, but the spec says cancelled trades stay in official risk until the next day. They were dropped.

**Real example.** In the ticket I would write the proof line: The interface spec says include status CANCELLED on the as-of snapshot. The mart filter removed them. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0061. [Practical] SQL

**Question.** For the cancelled dropped in error case on 2026-03-25, what is the first SQL you run, and what result would confirm the count gap of 100?

**Answer.** I filter both sides to as_of_date 2026-03-25 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 100 and the amount gap is 60000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The same counts as an exclusion case, but the spec says cancelled trades stay in official risk until the next day. They were dropped.

**Real example.** A confirming result for cancelled dropped in error matches this proof: The interface spec says include status CANCELLED on the as-of snapshot. The mart filter removed them.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0062. [Practical] pandas

**Question.** How do you implement the cancelled dropped in error check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 100 and amount difference 60000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The same counts as an exclusion case, but the spec says cancelled trades stay in official risk until the next day. They were dropped.

**Real example.** On a tiny fixture for cancelled dropped in error, the expected evidence difference is count 100 and amount 60000.00. Prevention to encode beside the test: Fail the official run. Remove the unauthorized filter and add a test that a cancelled trade remains in the population.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0063. [Senior] Market risk and controls

**Question.** The desk asks whether the cancelled dropped in error issue on 2026-03-25 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 100 or the amount gap of 60000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The same counts as an exclusion case, but the spec says cancelled trades stay in official risk until the next day. They were dropped.

**Real example.** Evidence I would put on the bridge call for cancelled dropped in error: The interface spec says include status CANCELLED on the as-of snapshot. The mart filter removed them. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0064. [Scenario] Reconciliation

**Question.** On 2026-03-26 the trailer summed twice case has header count 2500 and detail or target count 2501. Header amount is 500000.00 and the compared amount is 1000000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -1 (header 2500 minus compared count 2501). The amount difference is -500000.00 (header 500000.00 minus compared amount 1000000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case trailer summed twice: The trailer row was loaded as a trade. Its amount column held the file total, so the detail sum roughly doubled and the row count is high by one. I would put count difference -1 and amount difference -500000.00 on the break summary for as-of 2026-03-26.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0065. [Scenario] Reconciliation

**Question.** For the trailer summed twice incident on 2026-03-26, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The trailer row was loaded as a trade. Its amount column held the file total, so the detail sum roughly doubled and the row count is high by one. The proof I require is: The last row has trade_id blank and notional equal to the header total. I tie that evidence to the count difference of -1 and the amount difference of -500000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for trailer summed twice: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0066. [Practical] Automation

**Question.** What permanent control do you add after the trailer summed twice incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reject a trailer or blank-key row. Compare header to detail after removing non-trade records. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-26 numbers at a small scale: count gap -1 and amount gap -500000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled trailer summed twice uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The trailer row was loaded as a trade. Its amount column held the file total, so the detail sum roughly doubled and the row count is high by one.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0067. [Scenario] Production support

**Question.** Support calls you about trailer summed twice on as-of 2026-03-26. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-26 and not a shifted server date. I reproduce the count gap of -1 and the amount gap of -500000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The trailer row was loaded as a trade. Its amount column held the file total, so the detail sum roughly doubled and the row count is high by one.

**Real example.** In the ticket I would write the proof line: The last row has trade_id blank and notional equal to the header total. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0068. [Practical] SQL

**Question.** For the trailer summed twice case on 2026-03-26, what is the first SQL you run, and what result would confirm the count gap of -1?

**Answer.** I filter both sides to as_of_date 2026-03-26 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -1 and the amount gap is -500000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The trailer row was loaded as a trade. Its amount column held the file total, so the detail sum roughly doubled and the row count is high by one.

**Real example.** A confirming result for trailer summed twice matches this proof: The last row has trade_id blank and notional equal to the header total.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0069. [Practical] pandas

**Question.** How do you implement the trailer summed twice check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -1 and amount difference -500000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The trailer row was loaded as a trade. Its amount column held the file total, so the detail sum roughly doubled and the row count is high by one.

**Real example.** On a tiny fixture for trailer summed twice, the expected evidence difference is count -1 and amount -500000.00. Prevention to encode beside the test: Reject a trailer or blank-key row. Compare header to detail after removing non-trade records.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0070. [Senior] Market risk and controls

**Question.** The desk asks whether the trailer summed twice issue on 2026-03-26 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -1 or the amount gap of -500000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The trailer row was loaded as a trade. Its amount column held the file total, so the detail sum roughly doubled and the row count is high by one.

**Real example.** Evidence I would put on the bridge call for trailer summed twice: The last row has trade_id blank and notional equal to the header total. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0071. [Scenario] Reconciliation

**Question.** On 2026-03-27 the timezone date shift case has header count 2220 and detail or target count 2220. Header amount is 333000.00 and the compared amount is 333000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2220 minus compared count 2220). The amount difference is 0.00 (header 333000.00 minus compared amount 333000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case timezone date shift: The file is Friday's New York close, but the loader used UTC now and stamped Saturday. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-03-27.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0072. [Scenario] Reconciliation

**Question.** For the timezone date shift incident on 2026-03-27, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The file is Friday's New York close, but the loader used UTC now and stamped Saturday. The proof I require is: File name trades_20260327.csv and column as_of_date in the mart is 2026-03-28 after 20:00 New York. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for timezone date shift: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0073. [Practical] Automation

**Question.** What permanent control do you add after the timezone date shift incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Pass --as-of-date. Do not derive the business date from the server clock. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-27 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled timezone date shift uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The file is Friday's New York close, but the loader used UTC now and stamped Saturday.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0074. [Scenario] Production support

**Question.** Support calls you about timezone date shift on as-of 2026-03-27. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-27 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The file is Friday's New York close, but the loader used UTC now and stamped Saturday.

**Real example.** In the ticket I would write the proof line: File name trades_20260327.csv and column as_of_date in the mart is 2026-03-28 after 20:00 New York. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0075. [Practical] SQL

**Question.** For the timezone date shift case on 2026-03-27, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-03-27 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The file is Friday's New York close, but the loader used UTC now and stamped Saturday.

**Real example.** A confirming result for timezone date shift matches this proof: File name trades_20260327.csv and column as_of_date in the mart is 2026-03-28 after 20:00 New York.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0076. [Practical] pandas

**Question.** How do you implement the timezone date shift check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The file is Friday's New York close, but the loader used UTC now and stamped Saturday.

**Real example.** On a tiny fixture for timezone date shift, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Pass --as-of-date. Do not derive the business date from the server clock.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0077. [Senior] Market risk and controls

**Question.** The desk asks whether the timezone date shift issue on 2026-03-27 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The file is Friday's New York close, but the loader used UTC now and stamped Saturday.

**Real example.** Evidence I would put on the bridge call for timezone date shift: File name trades_20260327.csv and column as_of_date in the mart is 2026-03-28 after 20:00 New York. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0078. [Scenario] Reconciliation

**Question.** On 2026-03-28 the late trades skipped case has header count 5100 and detail or target count 5088. Header amount is 880000.00 and the compared amount is 875500.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 12 (header 5100 minus compared count 5088). The amount difference is 4500.00 (header 880000.00 minus compared amount 875500.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case late trades skipped: Twelve trades with an earlier update timestamp arrived after the watermark moved. The incremental job skipped them. I would put count difference 12 and amount difference 4500.00 on the break summary for as-of 2026-03-28.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0079. [Scenario] Reconciliation

**Question.** For the late trades skipped incident on 2026-03-28, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Twelve trades with an earlier update timestamp arrived after the watermark moved. The incremental job skipped them. The proof I require is: Those twelve keys are in the source log with update_ts before the watermark and insert_ts after the load. I tie that evidence to the count difference of 12 and the amount difference of 4500.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for late trades skipped: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0080. [Practical] Automation

**Question.** What permanent control do you add after the late trades skipped incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Do not advance the watermark until the load commits. Add a late-arrival reconcile against the source log. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-28 numbers at a small scale: count gap 12 and amount gap 4500.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled late trades skipped uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Twelve trades with an earlier update timestamp arrived after the watermark moved. The incremental job skipped them.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0081. [Scenario] Production support

**Question.** Support calls you about late trades skipped on as-of 2026-03-28. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-28 and not a shifted server date. I reproduce the count gap of 12 and the amount gap of 4500.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Twelve trades with an earlier update timestamp arrived after the watermark moved. The incremental job skipped them.

**Real example.** In the ticket I would write the proof line: Those twelve keys are in the source log with update_ts before the watermark and insert_ts after the load. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0082. [Practical] SQL

**Question.** For the late trades skipped case on 2026-03-28, what is the first SQL you run, and what result would confirm the count gap of 12?

**Answer.** I filter both sides to as_of_date 2026-03-28 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 12 and the amount gap is 4500.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Twelve trades with an earlier update timestamp arrived after the watermark moved. The incremental job skipped them.

**Real example.** A confirming result for late trades skipped matches this proof: Those twelve keys are in the source log with update_ts before the watermark and insert_ts after the load.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0083. [Practical] pandas

**Question.** How do you implement the late trades skipped check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 12 and amount difference 4500.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Twelve trades with an earlier update timestamp arrived after the watermark moved. The incremental job skipped them.

**Real example.** On a tiny fixture for late trades skipped, the expected evidence difference is count 12 and amount 4500.00. Prevention to encode beside the test: Do not advance the watermark until the load commits. Add a late-arrival reconcile against the source log.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0084. [Senior] Market risk and controls

**Question.** The desk asks whether the late trades skipped issue on 2026-03-28 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 12 or the amount gap of 4500.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Twelve trades with an earlier update timestamp arrived after the watermark moved. The incremental job skipped them.

**Real example.** Evidence I would put on the bridge call for late trades skipped: Those twelve keys are in the source log with update_ts before the watermark and insert_ts after the load. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0085. [Scenario] Reconciliation

**Question.** On 2026-03-31 the fan-out merge case has header count 1000 and detail or target count 1000. Header amount is 410000.00 and the compared amount is 455000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1000 minus compared count 1000). The amount difference is -45000.00 (header 410000.00 minus compared amount 455000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case fan-out merge: Target is unique. Source has duplicate trade_ids. The merge repeated target amounts and inflated the comparison. I would put count difference 0 and amount difference -45000.00 on the break summary for as-of 2026-03-31.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0086. [Scenario] Reconciliation

**Question.** For the fan-out merge incident on 2026-03-31, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Target is unique. Source has duplicate trade_ids. The merge repeated target amounts and inflated the comparison. The proof I require is: Source COUNT(*) is 1040 and COUNT(DISTINCT trade_id) is 1000. One key appears 41 times. I tie that evidence to the count difference of 0 and the amount difference of -45000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for fan-out merge: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0087. [Practical] Automation

**Question.** What permanent control do you add after the fan-out merge incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Assert uniqueness before the merge. Fail the run and publish the duplicate keys. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-03-31 numbers at a small scale: count gap 0 and amount gap -45000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled fan-out merge uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Target is unique. Source has duplicate trade_ids. The merge repeated target amounts and inflated the comparison.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0088. [Scenario] Production support

**Question.** Support calls you about fan-out merge on as-of 2026-03-31. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-03-31 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of -45000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Target is unique. Source has duplicate trade_ids. The merge repeated target amounts and inflated the comparison.

**Real example.** In the ticket I would write the proof line: Source COUNT(*) is 1040 and COUNT(DISTINCT trade_id) is 1000. One key appears 41 times. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0089. [Practical] SQL

**Question.** For the fan-out merge case on 2026-03-31, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-03-31 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is -45000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Target is unique. Source has duplicate trade_ids. The merge repeated target amounts and inflated the comparison.

**Real example.** A confirming result for fan-out merge matches this proof: Source COUNT(*) is 1040 and COUNT(DISTINCT trade_id) is 1000. One key appears 41 times.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0090. [Practical] pandas

**Question.** How do you implement the fan-out merge check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference -45000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Target is unique. Source has duplicate trade_ids. The merge repeated target amounts and inflated the comparison.

**Real example.** On a tiny fixture for fan-out merge, the expected evidence difference is count 0 and amount -45000.00. Prevention to encode beside the test: Assert uniqueness before the merge. Fail the run and publish the duplicate keys.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0091. [Senior] Market risk and controls

**Question.** The desk asks whether the fan-out merge issue on 2026-03-31 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of -45000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Target is unique. Source has duplicate trade_ids. The merge repeated target amounts and inflated the comparison.

**Real example.** Evidence I would put on the bridge call for fan-out merge: Source COUNT(*) is 1040 and COUNT(DISTINCT trade_id) is 1000. One key appears 41 times. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0092. [Scenario] Reconciliation

**Question.** On 2026-04-01 the offsetting books case has header count 2000 and detail or target count 2000. Header amount is 600000.00 and the compared amount is 600000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2000 minus compared count 2000). The amount difference is 0.00 (header 600000.00 minus compared amount 600000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case offsetting books: Firm-level notional matches, but book A is 50,000 high and book B is 50,000 low. Two trades carry the wrong book_id. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-01.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0093. [Scenario] Reconciliation

**Question.** For the offsetting books incident on 2026-04-01, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Firm-level notional matches, but book A is 50,000 high and book B is 50,000 low. Two trades carry the wrong book_id. The proof I require is: Book-level full outer totals show +50000 and -50000. Key-level compare shows two book_id mismatches. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for offsetting books: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0094. [Practical] Automation

**Question.** What permanent control do you add after the offsetting books incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reconcile by book and by key. A firm total alone can hide a mapping error. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-01 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled offsetting books uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Firm-level notional matches, but book A is 50,000 high and book B is 50,000 low. Two trades carry the wrong book_id.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0095. [Scenario] Production support

**Question.** Support calls you about offsetting books on as-of 2026-04-01. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-01 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Firm-level notional matches, but book A is 50,000 high and book B is 50,000 low. Two trades carry the wrong book_id.

**Real example.** In the ticket I would write the proof line: Book-level full outer totals show +50000 and -50000. Key-level compare shows two book_id mismatches. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0096. [Practical] SQL

**Question.** For the offsetting books case on 2026-04-01, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-01 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Firm-level notional matches, but book A is 50,000 high and book B is 50,000 low. Two trades carry the wrong book_id.

**Real example.** A confirming result for offsetting books matches this proof: Book-level full outer totals show +50000 and -50000. Key-level compare shows two book_id mismatches.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0097. [Practical] pandas

**Question.** How do you implement the offsetting books check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Firm-level notional matches, but book A is 50,000 high and book B is 50,000 low. Two trades carry the wrong book_id.

**Real example.** On a tiny fixture for offsetting books, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Reconcile by book and by key. A firm total alone can hide a mapping error.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0098. [Senior] Market risk and controls

**Question.** The desk asks whether the offsetting books issue on 2026-04-01 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Firm-level notional matches, but book A is 50,000 high and book B is 50,000 low. Two trades carry the wrong book_id.

**Real example.** Evidence I would put on the bridge call for offsetting books: Book-level full outer totals show +50000 and -50000. Key-level compare shows two book_id mismatches. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0099. [Scenario] Reconciliation

**Question.** On 2026-04-02 the stale fx case has header count 150 and detail or target count 150. Header amount is 900000.00 and the compared amount is 882000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 150 minus compared count 150). The amount difference is 18000.00 (header 900000.00 minus compared amount 882000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case stale fx: Local currency ties. USD is short because Thursday's FX rate was used for Friday. I would put count difference 0 and amount difference 18000.00 on the break summary for as-of 2026-04-02.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0100. [Scenario] Reconciliation

**Question.** For the stale fx incident on 2026-04-02, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Local currency ties. USD is short because Thursday's FX rate was used for Friday. The proof I require is: fx_rate.as_of_date is 2026-04-01 while the risk as-of is 2026-04-02. Local sums match exactly. I tie that evidence to the count difference of 0 and the amount difference of 18000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for stale fx: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0101. [Practical] Automation

**Question.** What permanent control do you add after the stale fx incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Add a market-data timeliness rule. Convert with the rate dated for the risk as-of unless a holiday rule says otherwise. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-02 numbers at a small scale: count gap 0 and amount gap 18000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled stale fx uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Local currency ties. USD is short because Thursday's FX rate was used for Friday.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0102. [Scenario] Production support

**Question.** Support calls you about stale fx on as-of 2026-04-02. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-02 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 18000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Local currency ties. USD is short because Thursday's FX rate was used for Friday.

**Real example.** In the ticket I would write the proof line: fx_rate.as_of_date is 2026-04-01 while the risk as-of is 2026-04-02. Local sums match exactly. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0103. [Practical] SQL

**Question.** For the stale fx case on 2026-04-02, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-02 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 18000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Local currency ties. USD is short because Thursday's FX rate was used for Friday.

**Real example.** A confirming result for stale fx matches this proof: fx_rate.as_of_date is 2026-04-01 while the risk as-of is 2026-04-02. Local sums match exactly.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0104. [Practical] pandas

**Question.** How do you implement the stale fx check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 18000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Local currency ties. USD is short because Thursday's FX rate was used for Friday.

**Real example.** On a tiny fixture for stale fx, the expected evidence difference is count 0 and amount 18000.00. Prevention to encode beside the test: Add a market-data timeliness rule. Convert with the rate dated for the risk as-of unless a holiday rule says otherwise.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0105. [Senior] Market risk and controls

**Question.** The desk asks whether the stale fx issue on 2026-04-02 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 18000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Local currency ties. USD is short because Thursday's FX rate was used for Friday.

**Real example.** Evidence I would put on the bridge call for stale fx: fx_rate.as_of_date is 2026-04-01 while the risk as-of is 2026-04-02. Local sums match exactly. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0106. [Scenario] Reconciliation

**Question.** On 2026-04-03 the schema rename case has header count 4300 and detail or target count 0. Header amount is 1200000.00 and the compared amount is 0. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 4300 (header 4300 minus compared count 0). The amount difference is 1200000.00 (header 1200000.00 minus compared amount 0). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case schema rename: Upstream renamed notional to notional_usd. The reader threw a key error and the operator reran with an old script that filled zeros. I would put count difference 4300 and amount difference 1200000.00 on the break summary for as-of 2026-04-03.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0107. [Scenario] Reconciliation

**Question.** For the schema rename incident on 2026-04-03, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Upstream renamed notional to notional_usd. The reader threw a key error and the operator reran with an old script that filled zeros. The proof I require is: The file header contains notional_usd and does not contain notional. I tie that evidence to the count difference of 4300 and the amount difference of 1200000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for schema rename: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0108. [Practical] Automation

**Question.** What permanent control do you add after the schema rename incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Fail on schema drift before load. Version the file contract. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-03 numbers at a small scale: count gap 4300 and amount gap 1200000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled schema rename uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Upstream renamed notional to notional_usd. The reader threw a key error and the operator reran with an old script that filled zeros.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0109. [Scenario] Production support

**Question.** Support calls you about schema rename on as-of 2026-04-03. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-03 and not a shifted server date. I reproduce the count gap of 4300 and the amount gap of 1200000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Upstream renamed notional to notional_usd. The reader threw a key error and the operator reran with an old script that filled zeros.

**Real example.** In the ticket I would write the proof line: The file header contains notional_usd and does not contain notional. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0110. [Practical] SQL

**Question.** For the schema rename case on 2026-04-03, what is the first SQL you run, and what result would confirm the count gap of 4300?

**Answer.** I filter both sides to as_of_date 2026-04-03 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 4300 and the amount gap is 1200000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Upstream renamed notional to notional_usd. The reader threw a key error and the operator reran with an old script that filled zeros.

**Real example.** A confirming result for schema rename matches this proof: The file header contains notional_usd and does not contain notional.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0111. [Practical] pandas

**Question.** How do you implement the schema rename check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 4300 and amount difference 1200000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Upstream renamed notional to notional_usd. The reader threw a key error and the operator reran with an old script that filled zeros.

**Real example.** On a tiny fixture for schema rename, the expected evidence difference is count 4300 and amount 1200000.00. Prevention to encode beside the test: Fail on schema drift before load. Version the file contract.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0112. [Senior] Market risk and controls

**Question.** The desk asks whether the schema rename issue on 2026-04-03 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 4300 or the amount gap of 1200000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Upstream renamed notional to notional_usd. The reader threw a key error and the operator reran with an old script that filled zeros.

**Real example.** Evidence I would put on the bridge call for schema rename: The file header contains notional_usd and does not contain notional. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0113. [Scenario] Reconciliation

**Question.** On 2026-04-06 the partial commit case has header count 3000 and detail or target count 900. Header amount is 1500000.00 and the compared amount is 420000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 2100 (header 3000 minus compared count 900). The amount difference is 1080000.00 (header 1500000.00 minus compared amount 420000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case partial commit: The loader committed per book and died on the fourth book. Three books are published and seven are missing. I would put count difference 2100 and amount difference 1080000.00 on the break summary for as-of 2026-04-06.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0114. [Scenario] Reconciliation

**Question.** For the partial commit incident on 2026-04-06, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The loader committed per book and died on the fourth book. Three books are published and seven are missing. The proof I require is: The log traceback is mid-loop. risk_position contains 3 distinct book_ids for that date. I tie that evidence to the count difference of 2100 and the amount difference of 1080000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for partial commit: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0115. [Practical] Automation

**Question.** What permanent control do you add after the partial commit incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Publish one as-of date in a single transaction or swap a shadow partition only after controls pass. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-06 numbers at a small scale: count gap 2100 and amount gap 1080000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled partial commit uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The loader committed per book and died on the fourth book. Three books are published and seven are missing.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0116. [Scenario] Production support

**Question.** Support calls you about partial commit on as-of 2026-04-06. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-06 and not a shifted server date. I reproduce the count gap of 2100 and the amount gap of 1080000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The loader committed per book and died on the fourth book. Three books are published and seven are missing.

**Real example.** In the ticket I would write the proof line: The log traceback is mid-loop. risk_position contains 3 distinct book_ids for that date. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0117. [Practical] SQL

**Question.** For the partial commit case on 2026-04-06, what is the first SQL you run, and what result would confirm the count gap of 2100?

**Answer.** I filter both sides to as_of_date 2026-04-06 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 2100 and the amount gap is 1080000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The loader committed per book and died on the fourth book. Three books are published and seven are missing.

**Real example.** A confirming result for partial commit matches this proof: The log traceback is mid-loop. risk_position contains 3 distinct book_ids for that date.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0118. [Practical] pandas

**Question.** How do you implement the partial commit check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 2100 and amount difference 1080000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The loader committed per book and died on the fourth book. Three books are published and seven are missing.

**Real example.** On a tiny fixture for partial commit, the expected evidence difference is count 2100 and amount 1080000.00. Prevention to encode beside the test: Publish one as-of date in a single transaction or swap a shadow partition only after controls pass.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0119. [Senior] Market risk and controls

**Question.** The desk asks whether the partial commit issue on 2026-04-06 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 2100 or the amount gap of 1080000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The loader committed per book and died on the fourth book. Three books are published and seven are missing.

**Real example.** Evidence I would put on the bridge call for partial commit: The log traceback is mid-loop. risk_position contains 3 distinct book_ids for that date. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0120. [Scenario] Reconciliation

**Question.** On 2026-04-07 the positional shift case has header count 800 and detail or target count 800. Header amount is 275000.00 and the compared amount is 99012.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 800 minus compared count 800). The amount difference is 175988.00 (header 275000.00 minus compared amount 99012.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case positional shift: A new column was inserted in a positional file. Quantity landed in the notional field. I would put count difference 0 and amount difference 175988.00 on the break summary for as-of 2026-04-07.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0121. [Scenario] Reconciliation

**Question.** For the positional shift incident on 2026-04-07, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A new column was inserted in a positional file. Quantity landed in the notional field. The proof I require is: A sample row shows quantity 100 in the notional column and a currency code in the book column. I tie that evidence to the count difference of 0 and the amount difference of 175988.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for positional shift: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0122. [Practical] Automation

**Question.** What permanent control do you add after the positional shift incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Prefer a named header contract. For positional files, pin column indexes and fail when the width changes. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-07 numbers at a small scale: count gap 0 and amount gap 175988.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled positional shift uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A new column was inserted in a positional file. Quantity landed in the notional field.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0123. [Scenario] Production support

**Question.** Support calls you about positional shift on as-of 2026-04-07. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-07 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 175988.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A new column was inserted in a positional file. Quantity landed in the notional field.

**Real example.** In the ticket I would write the proof line: A sample row shows quantity 100 in the notional column and a currency code in the book column. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0124. [Practical] SQL

**Question.** For the positional shift case on 2026-04-07, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-07 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 175988.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A new column was inserted in a positional file. Quantity landed in the notional field.

**Real example.** A confirming result for positional shift matches this proof: A sample row shows quantity 100 in the notional column and a currency code in the book column.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0125. [Practical] pandas

**Question.** How do you implement the positional shift check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 175988.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A new column was inserted in a positional file. Quantity landed in the notional field.

**Real example.** On a tiny fixture for positional shift, the expected evidence difference is count 0 and amount 175988.00. Prevention to encode beside the test: Prefer a named header contract. For positional files, pin column indexes and fail when the width changes.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0126. [Senior] Market risk and controls

**Question.** The desk asks whether the positional shift issue on 2026-04-07 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 175988.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A new column was inserted in a positional file. Quantity landed in the notional field.

**Real example.** Evidence I would put on the bridge call for positional shift: A sample row shows quantity 100 in the notional column and a currency code in the book column. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0127. [Scenario] Reconciliation

**Question.** On 2026-04-08 the mdy date case has header count 50 and detail or target count 12. Header amount is 60000.00 and the compared amount is 15000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 38 (header 50 minus compared count 12). The amount difference is 45000.00 (header 60000.00 minus compared amount 15000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case mdy date: The feed sent 04/08/2026. One parser read 8 April and another read 4 August, so most rows fell out of the as-of filter. I would put count difference 38 and amount difference 45000.00 on the break summary for as-of 2026-04-08.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0128. [Scenario] Reconciliation

**Question.** For the mdy date incident on 2026-04-08, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The feed sent 04/08/2026. One parser read 8 April and another read 4 August, so most rows fell out of the as-of filter. The proof I require is: Raw values are 04/08/2026. The business confirmed US format, 8 April 2026. I tie that evidence to the count difference of 38 and the amount difference of 45000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for mdy date: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0129. [Practical] Automation

**Question.** What permanent control do you add after the mdy date incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Accept only ISO dates, or pin an explicit format in the contract. Never infer day and month from locale. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-08 numbers at a small scale: count gap 38 and amount gap 45000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled mdy date uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The feed sent 04/08/2026. One parser read 8 April and another read 4 August, so most rows fell out of the as-of filter.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0130. [Scenario] Production support

**Question.** Support calls you about mdy date on as-of 2026-04-08. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-08 and not a shifted server date. I reproduce the count gap of 38 and the amount gap of 45000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The feed sent 04/08/2026. One parser read 8 April and another read 4 August, so most rows fell out of the as-of filter.

**Real example.** In the ticket I would write the proof line: Raw values are 04/08/2026. The business confirmed US format, 8 April 2026. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0131. [Practical] SQL

**Question.** For the mdy date case on 2026-04-08, what is the first SQL you run, and what result would confirm the count gap of 38?

**Answer.** I filter both sides to as_of_date 2026-04-08 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 38 and the amount gap is 45000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The feed sent 04/08/2026. One parser read 8 April and another read 4 August, so most rows fell out of the as-of filter.

**Real example.** A confirming result for mdy date matches this proof: Raw values are 04/08/2026. The business confirmed US format, 8 April 2026.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0132. [Practical] pandas

**Question.** How do you implement the mdy date check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 38 and amount difference 45000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The feed sent 04/08/2026. One parser read 8 April and another read 4 August, so most rows fell out of the as-of filter.

**Real example.** On a tiny fixture for mdy date, the expected evidence difference is count 38 and amount 45000.00. Prevention to encode beside the test: Accept only ISO dates, or pin an explicit format in the contract. Never infer day and month from locale.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0133. [Senior] Market risk and controls

**Question.** The desk asks whether the mdy date issue on 2026-04-08 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 38 or the amount gap of 45000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The feed sent 04/08/2026. One parser read 8 April and another read 4 August, so most rows fell out of the as-of filter.

**Real example.** Evidence I would put on the bridge call for mdy date: Raw values are 04/08/2026. The business confirmed US format, 8 April 2026. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0134. [Scenario] Reconciliation

**Question.** On 2026-04-09 the null amounts hidden by sum case has header count 700 and detail or target count 700. Header amount is 210000.00 and the compared amount is 209000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 700 minus compared count 700). The amount difference is 1000.00 (header 210000.00 minus compared amount 209000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case null amounts hidden by sum: Row counts match. SUM skips five null notionals that total 1000.00 on the source extract. I would put count difference 0 and amount difference 1000.00 on the break summary for as-of 2026-04-09.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0135. [Scenario] Reconciliation

**Question.** For the null amounts hidden by sum incident on 2026-04-09, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Row counts match. SUM skips five null notionals that total 1000.00 on the source extract. The proof I require is: COUNT(notional) is 695 while COUNT(*) is 700. The five keys have notional NULL. I tie that evidence to the count difference of 0 and the amount difference of 1000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for null amounts hidden by sum: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0136. [Practical] Automation

**Question.** What permanent control do you add after the null amounts hidden by sum incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Add an explicit null-amount rule. Do not rely on SUM alone for completeness. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-09 numbers at a small scale: count gap 0 and amount gap 1000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled null amounts hidden by sum uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Row counts match. SUM skips five null notionals that total 1000.00 on the source extract.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0137. [Scenario] Production support

**Question.** Support calls you about null amounts hidden by sum on as-of 2026-04-09. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-09 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 1000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Row counts match. SUM skips five null notionals that total 1000.00 on the source extract.

**Real example.** In the ticket I would write the proof line: COUNT(notional) is 695 while COUNT(*) is 700. The five keys have notional NULL. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0138. [Practical] SQL

**Question.** For the null amounts hidden by sum case on 2026-04-09, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-09 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 1000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Row counts match. SUM skips five null notionals that total 1000.00 on the source extract.

**Real example.** A confirming result for null amounts hidden by sum matches this proof: COUNT(notional) is 695 while COUNT(*) is 700. The five keys have notional NULL.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0139. [Practical] pandas

**Question.** How do you implement the null amounts hidden by sum check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 1000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Row counts match. SUM skips five null notionals that total 1000.00 on the source extract.

**Real example.** On a tiny fixture for null amounts hidden by sum, the expected evidence difference is count 0 and amount 1000.00. Prevention to encode beside the test: Add an explicit null-amount rule. Do not rely on SUM alone for completeness.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0140. [Senior] Market risk and controls

**Question.** The desk asks whether the null amounts hidden by sum issue on 2026-04-09 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 1000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Row counts match. SUM skips five null notionals that total 1000.00 on the source extract.

**Real example.** Evidence I would put on the bridge call for null amounts hidden by sum: COUNT(notional) is 695 while COUNT(*) is 700. The five keys have notional NULL. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0141. [Scenario] Reconciliation

**Question.** On 2026-04-10 the whitespace key case has header count 90 and detail or target count 90. Header amount is 45000.00 and the compared amount is 45000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 90 minus compared count 90). The amount difference is 0.00 (header 45000.00 minus compared amount 45000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case whitespace key: Keys look duplicated and also missing. 'T100' and 'T100 ' differ only by a trailing space. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-10.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0142. [Scenario] Reconciliation

**Question.** For the whitespace key incident on 2026-04-10, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Keys look duplicated and also missing. 'T100' and 'T100 ' differ only by a trailing space. The proof I require is: LEN(trade_id) differs for the same visible id. After TRIM, the duplicate query returns the key. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for whitespace key: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0143. [Practical] Automation

**Question.** What permanent control do you add after the whitespace key incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Trim identifiers before uniqueness and joins. Test a padded key. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-10 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled whitespace key uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Keys look duplicated and also missing. 'T100' and 'T100 ' differ only by a trailing space.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0144. [Scenario] Production support

**Question.** Support calls you about whitespace key on as-of 2026-04-10. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-10 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Keys look duplicated and also missing. 'T100' and 'T100 ' differ only by a trailing space.

**Real example.** In the ticket I would write the proof line: LEN(trade_id) differs for the same visible id. After TRIM, the duplicate query returns the key. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0145. [Practical] SQL

**Question.** For the whitespace key case on 2026-04-10, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-10 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Keys look duplicated and also missing. 'T100' and 'T100 ' differ only by a trailing space.

**Real example.** A confirming result for whitespace key matches this proof: LEN(trade_id) differs for the same visible id. After TRIM, the duplicate query returns the key.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0146. [Practical] pandas

**Question.** How do you implement the whitespace key check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Keys look duplicated and also missing. 'T100' and 'T100 ' differ only by a trailing space.

**Real example.** On a tiny fixture for whitespace key, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Trim identifiers before uniqueness and joins. Test a padded key.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0147. [Senior] Market risk and controls

**Question.** The desk asks whether the whitespace key issue on 2026-04-10 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Keys look duplicated and also missing. 'T100' and 'T100 ' differ only by a trailing space.

**Real example.** Evidence I would put on the bridge call for whitespace key: LEN(trade_id) differs for the same visible id. After TRIM, the duplicate query returns the key. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0148. [Scenario] Reconciliation

**Question.** On 2026-04-13 the case sensitive key case has header count 40 and detail or target count 40. Header amount is 88000.00 and the compared amount is 88000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 40 minus compared count 40). The amount difference is 0.00 (header 88000.00 minus compared amount 88000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case case sensitive key: The source system uses 'abc123' and the mart loader uppercased it to 'ABC123'. The database collation is case sensitive, so the join misses. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-13.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0149. [Scenario] Reconciliation

**Question.** For the case sensitive key incident on 2026-04-13, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The source system uses 'abc123' and the mart loader uppercased it to 'ABC123'. The database collation is case sensitive, so the join misses. The proof I require is: A binary or case-sensitive compare shows zero matches until UPPER is applied on both sides. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for case sensitive key: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0150. [Practical] Automation

**Question.** What permanent control do you add after the case sensitive key incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Normalize case in the contract. State it in the reconcile SQL so both sides use the same expression. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-13 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled case sensitive key uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The source system uses 'abc123' and the mart loader uppercased it to 'ABC123'. The database collation is case sensitive, so the join misses.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0151. [Scenario] Production support

**Question.** Support calls you about case sensitive key on as-of 2026-04-13. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-13 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The source system uses 'abc123' and the mart loader uppercased it to 'ABC123'. The database collation is case sensitive, so the join misses.

**Real example.** In the ticket I would write the proof line: A binary or case-sensitive compare shows zero matches until UPPER is applied on both sides. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0152. [Practical] SQL

**Question.** For the case sensitive key case on 2026-04-13, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-13 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The source system uses 'abc123' and the mart loader uppercased it to 'ABC123'. The database collation is case sensitive, so the join misses.

**Real example.** A confirming result for case sensitive key matches this proof: A binary or case-sensitive compare shows zero matches until UPPER is applied on both sides.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0153. [Practical] pandas

**Question.** How do you implement the case sensitive key check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The source system uses 'abc123' and the mart loader uppercased it to 'ABC123'. The database collation is case sensitive, so the join misses.

**Real example.** On a tiny fixture for case sensitive key, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Normalize case in the contract. State it in the reconcile SQL so both sides use the same expression.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0154. [Senior] Market risk and controls

**Question.** The desk asks whether the case sensitive key issue on 2026-04-13 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The source system uses 'abc123' and the mart loader uppercased it to 'ABC123'. The database collation is case sensitive, so the join misses.

**Real example.** Evidence I would put on the bridge call for case sensitive key: A binary or case-sensitive compare shows zero matches until UPPER is applied on both sides. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0155. [Scenario] Reconciliation

**Question.** On 2026-04-14 the excel scientific notation case has header count 15 and detail or target count 15. Header amount is 12000.00 and the compared amount is 12000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 15 minus compared count 15). The amount difference is 0.00 (header 12000.00 minus compared amount 12000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case excel scientific notation: UAT was done in Excel. A 16-digit trade id was saved in scientific notation and no longer matches the database. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-14.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0156. [Scenario] Reconciliation

**Question.** For the excel scientific notation incident on 2026-04-14, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: UAT was done in Excel. A 16-digit trade id was saved in scientific notation and no longer matches the database. The proof I require is: The csv shows 1.23457E+15 after someone saved the break extract. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for excel scientific notation: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0157. [Practical] Automation

**Question.** What permanent control do you add after the excel scientific notation incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Keep long identifiers as text. The runbook says not to save over the source in Excel. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-14 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled excel scientific notation uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: UAT was done in Excel. A 16-digit trade id was saved in scientific notation and no longer matches the database.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0158. [Scenario] Production support

**Question.** Support calls you about excel scientific notation on as-of 2026-04-14. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-14 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: UAT was done in Excel. A 16-digit trade id was saved in scientific notation and no longer matches the database.

**Real example.** In the ticket I would write the proof line: The csv shows 1.23457E+15 after someone saved the break extract. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0159. [Practical] SQL

**Question.** For the excel scientific notation case on 2026-04-14, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-14 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: UAT was done in Excel. A 16-digit trade id was saved in scientific notation and no longer matches the database.

**Real example.** A confirming result for excel scientific notation matches this proof: The csv shows 1.23457E+15 after someone saved the break extract.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0160. [Practical] pandas

**Question.** How do you implement the excel scientific notation check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: UAT was done in Excel. A 16-digit trade id was saved in scientific notation and no longer matches the database.

**Real example.** On a tiny fixture for excel scientific notation, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Keep long identifiers as text. The runbook says not to save over the source in Excel.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0161. [Senior] Market risk and controls

**Question.** The desk asks whether the excel scientific notation issue on 2026-04-14 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: UAT was done in Excel. A 16-digit trade id was saved in scientific notation and no longer matches the database.

**Real example.** Evidence I would put on the bridge call for excel scientific notation: The csv shows 1.23457E+15 after someone saved the break extract. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0162. [Scenario] Reconciliation

**Question.** On 2026-04-15 the bom header case has header count 100 and detail or target count 0. Header amount is 30000.00 and the compared amount is 0. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 100 (header 100 minus compared count 0). The amount difference is 30000.00 (header 30000.00 minus compared amount 0). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case bom header: The file is UTF-8 with a BOM. The first column name is '\ufefftrade_id', so the schema check says trade_id is missing. I would put count difference 100 and amount difference 30000.00 on the break summary for as-of 2026-04-15.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0163. [Scenario] Reconciliation

**Question.** For the bom header incident on 2026-04-15, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The file is UTF-8 with a BOM. The first column name is '\ufefftrade_id', so the schema check says trade_id is missing. The proof I require is: repr of the header starts with the BOM character. The rest of the file is fine. I tie that evidence to the count difference of 100 and the amount difference of 30000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for bom header: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0164. [Practical] Automation

**Question.** What permanent control do you add after the bom header incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Use utf-8-sig or strip a BOM. Fail with a clear schema message. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-15 numbers at a small scale: count gap 100 and amount gap 30000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled bom header uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The file is UTF-8 with a BOM. The first column name is '\ufefftrade_id', so the schema check says trade_id is missing.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0165. [Scenario] Production support

**Question.** Support calls you about bom header on as-of 2026-04-15. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-15 and not a shifted server date. I reproduce the count gap of 100 and the amount gap of 30000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The file is UTF-8 with a BOM. The first column name is '\ufefftrade_id', so the schema check says trade_id is missing.

**Real example.** In the ticket I would write the proof line: repr of the header starts with the BOM character. The rest of the file is fine. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0166. [Practical] SQL

**Question.** For the bom header case on 2026-04-15, what is the first SQL you run, and what result would confirm the count gap of 100?

**Answer.** I filter both sides to as_of_date 2026-04-15 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 100 and the amount gap is 30000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The file is UTF-8 with a BOM. The first column name is '\ufefftrade_id', so the schema check says trade_id is missing.

**Real example.** A confirming result for bom header matches this proof: repr of the header starts with the BOM character. The rest of the file is fine.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0167. [Practical] pandas

**Question.** How do you implement the bom header check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 100 and amount difference 30000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The file is UTF-8 with a BOM. The first column name is '\ufefftrade_id', so the schema check says trade_id is missing.

**Real example.** On a tiny fixture for bom header, the expected evidence difference is count 100 and amount 30000.00. Prevention to encode beside the test: Use utf-8-sig or strip a BOM. Fail with a clear schema message.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0168. [Senior] Market risk and controls

**Question.** The desk asks whether the bom header issue on 2026-04-15 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 100 or the amount gap of 30000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The file is UTF-8 with a BOM. The first column name is '\ufefftrade_id', so the schema check says trade_id is missing.

**Real example.** Evidence I would put on the bridge call for bom header: repr of the header starts with the BOM character. The rest of the file is fine. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0169. [Scenario] Reconciliation

**Question.** On 2026-04-16 the encoding case has header count 20 and detail or target count 19. Header amount is 8000.00 and the compared amount is 7600.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 20 minus compared count 19). The amount difference is 400.00 (header 8000.00 minus compared amount 7600.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case encoding: A book name contains a non-breaking character. A strict UTF-8 reader aborted the row and the operator used a loader that skipped bad lines. I would put count difference 1 and amount difference 400.00 on the break summary for as-of 2026-04-16.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0170. [Scenario] Reconciliation

**Question.** For the encoding incident on 2026-04-16, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A book name contains a non-breaking character. A strict UTF-8 reader aborted the row and the operator used a loader that skipped bad lines. The proof I require is: The source file is Latin-1. One book_id contains byte 0xA3. I tie that evidence to the count difference of 1 and the amount difference of 400.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for encoding: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0171. [Practical] Automation

**Question.** What permanent control do you add after the encoding incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Declare the encoding in the contract. A bad byte fails the file. Do not skip rows and continue. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-16 numbers at a small scale: count gap 1 and amount gap 400.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled encoding uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A book name contains a non-breaking character. A strict UTF-8 reader aborted the row and the operator used a loader that skipped bad lines.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0172. [Scenario] Production support

**Question.** Support calls you about encoding on as-of 2026-04-16. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-16 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 400.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A book name contains a non-breaking character. A strict UTF-8 reader aborted the row and the operator used a loader that skipped bad lines.

**Real example.** In the ticket I would write the proof line: The source file is Latin-1. One book_id contains byte 0xA3. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0173. [Practical] SQL

**Question.** For the encoding case on 2026-04-16, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-04-16 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 400.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A book name contains a non-breaking character. A strict UTF-8 reader aborted the row and the operator used a loader that skipped bad lines.

**Real example.** A confirming result for encoding matches this proof: The source file is Latin-1. One book_id contains byte 0xA3.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0174. [Practical] pandas

**Question.** How do you implement the encoding check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 400.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A book name contains a non-breaking character. A strict UTF-8 reader aborted the row and the operator used a loader that skipped bad lines.

**Real example.** On a tiny fixture for encoding, the expected evidence difference is count 1 and amount 400.00. Prevention to encode beside the test: Declare the encoding in the contract. A bad byte fails the file. Do not skip rows and continue.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0175. [Senior] Market risk and controls

**Question.** The desk asks whether the encoding issue on 2026-04-16 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 400.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A book name contains a non-breaking character. A strict UTF-8 reader aborted the row and the operator used a loader that skipped bad lines.

**Real example.** Evidence I would put on the bridge call for encoding: The source file is Latin-1. One book_id contains byte 0xA3. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0176. [Scenario] Reconciliation

**Question.** On 2026-04-17 the holiday price file case has header count 2500 and detail or target count 2500. Header amount is 6400000.00 and the compared amount is 6400000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2500 minus compared count 2500). The amount difference is 0.00 (header 6400000.00 minus compared amount 6400000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case holiday price file: Positions tie and VaR is stale. The price file is the previous business day because the holiday calendar marked a region as closed when it was open. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-17.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0177. [Scenario] Reconciliation

**Question.** For the holiday price file incident on 2026-04-17, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Positions tie and VaR is stale. The price file is the previous business day because the holiday calendar marked a region as closed when it was open. The proof I require is: price_file.as_of_date is 2026-04-16 and the risk as-of is 2026-04-17. Position sums match the trade file. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for holiday price file: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0178. [Practical] Automation

**Question.** What permanent control do you add after the holiday price file incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Add a price-date rule per region. Positions can pass while market data still fails the official run. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-17 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled holiday price file uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Positions tie and VaR is stale. The price file is the previous business day because the holiday calendar marked a region as closed when it was open.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0179. [Scenario] Production support

**Question.** Support calls you about holiday price file on as-of 2026-04-17. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-17 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Positions tie and VaR is stale. The price file is the previous business day because the holiday calendar marked a region as closed when it was open.

**Real example.** In the ticket I would write the proof line: price_file.as_of_date is 2026-04-16 and the risk as-of is 2026-04-17. Position sums match the trade file. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0180. [Practical] SQL

**Question.** For the holiday price file case on 2026-04-17, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-17 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Positions tie and VaR is stale. The price file is the previous business day because the holiday calendar marked a region as closed when it was open.

**Real example.** A confirming result for holiday price file matches this proof: price_file.as_of_date is 2026-04-16 and the risk as-of is 2026-04-17. Position sums match the trade file.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0181. [Practical] pandas

**Question.** How do you implement the holiday price file check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Positions tie and VaR is stale. The price file is the previous business day because the holiday calendar marked a region as closed when it was open.

**Real example.** On a tiny fixture for holiday price file, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Add a price-date rule per region. Positions can pass while market data still fails the official run.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0182. [Senior] Market risk and controls

**Question.** The desk asks whether the holiday price file issue on 2026-04-17 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Positions tie and VaR is stale. The price file is the previous business day because the holiday calendar marked a region as closed when it was open.

**Real example.** Evidence I would put on the bridge call for holiday price file: price_file.as_of_date is 2026-04-16 and the risk as-of is 2026-04-17. Position sums match the trade file. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0183. [Scenario] Reconciliation

**Question.** On 2026-04-20 the missing risk factor case has header count 1800 and detail or target count 1800. Header amount is 2300000.00 and the compared amount is 2300000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1800 minus compared count 1800). The amount difference is 0.00 (header 2300000.00 minus compared amount 2300000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case missing risk factor: Positions are complete. Sensitivities for SWAP_OPT are absent because the mapping table lost that product in a reference release. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-20.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0184. [Scenario] Reconciliation

**Question.** For the missing risk factor incident on 2026-04-20, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Positions are complete. Sensitivities for SWAP_OPT are absent because the mapping table lost that product in a reference release. The proof I require is: risk_position has 40 SWAP_OPT trades. sensitivity has zero rows for those trade_ids. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for missing risk factor: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0185. [Practical] Automation

**Question.** What permanent control do you add after the missing risk factor incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Fail the official sensitivity extract when an in-scope trade has no risk factor. Do not inner-join the map away. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-20 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled missing risk factor uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Positions are complete. Sensitivities for SWAP_OPT are absent because the mapping table lost that product in a reference release.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0186. [Scenario] Production support

**Question.** Support calls you about missing risk factor on as-of 2026-04-20. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-20 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Positions are complete. Sensitivities for SWAP_OPT are absent because the mapping table lost that product in a reference release.

**Real example.** In the ticket I would write the proof line: risk_position has 40 SWAP_OPT trades. sensitivity has zero rows for those trade_ids. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0187. [Practical] SQL

**Question.** For the missing risk factor case on 2026-04-20, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-20 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Positions are complete. Sensitivities for SWAP_OPT are absent because the mapping table lost that product in a reference release.

**Real example.** A confirming result for missing risk factor matches this proof: risk_position has 40 SWAP_OPT trades. sensitivity has zero rows for those trade_ids.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0188. [Practical] pandas

**Question.** How do you implement the missing risk factor check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Positions are complete. Sensitivities for SWAP_OPT are absent because the mapping table lost that product in a reference release.

**Real example.** On a tiny fixture for missing risk factor, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Fail the official sensitivity extract when an in-scope trade has no risk factor. Do not inner-join the map away.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0189. [Senior] Market risk and controls

**Question.** The desk asks whether the missing risk factor issue on 2026-04-20 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Positions are complete. Sensitivities for SWAP_OPT are absent because the mapping table lost that product in a reference release.

**Real example.** Evidence I would put on the bridge call for missing risk factor: risk_position has 40 SWAP_OPT trades. sensitivity has zero rows for those trade_ids. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0190. [Scenario] Reconciliation

**Question.** On 2026-04-21 the many to many map case has header count 100 and detail or target count 100. Header amount is 500000.00 and the compared amount is 500000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 100 minus compared count 100). The amount difference is 0.00 (header 500000.00 minus compared amount 500000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case many to many map: A product maps to two risk factors and the sensitivity loader duplicated notional across both without the specified split. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-21.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0191. [Scenario] Reconciliation

**Question.** For the many to many map incident on 2026-04-21, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A product maps to two risk factors and the sensitivity loader duplicated notional across both without the specified split. The proof I require is: Mapping table has two rows for product SW1. Sensitivity notional sum is double the position. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for many to many map: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0192. [Practical] Automation

**Question.** What permanent control do you add after the many to many map incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Grain of the map must be unique for a single-factor rule, or the split percentages must sum to 1. Test both. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-21 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled many to many map uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A product maps to two risk factors and the sensitivity loader duplicated notional across both without the specified split.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0193. [Scenario] Production support

**Question.** Support calls you about many to many map on as-of 2026-04-21. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-21 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A product maps to two risk factors and the sensitivity loader duplicated notional across both without the specified split.

**Real example.** In the ticket I would write the proof line: Mapping table has two rows for product SW1. Sensitivity notional sum is double the position. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0194. [Practical] SQL

**Question.** For the many to many map case on 2026-04-21, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-21 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A product maps to two risk factors and the sensitivity loader duplicated notional across both without the specified split.

**Real example.** A confirming result for many to many map matches this proof: Mapping table has two rows for product SW1. Sensitivity notional sum is double the position.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0195. [Practical] pandas

**Question.** How do you implement the many to many map check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A product maps to two risk factors and the sensitivity loader duplicated notional across both without the specified split.

**Real example.** On a tiny fixture for many to many map, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Grain of the map must be unique for a single-factor rule, or the split percentages must sum to 1. Test both.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0196. [Senior] Market risk and controls

**Question.** The desk asks whether the many to many map issue on 2026-04-21 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A product maps to two risk factors and the sensitivity loader duplicated notional across both without the specified split.

**Real example.** Evidence I would put on the bridge call for many to many map: Mapping table has two rows for product SW1. Sensitivity notional sum is double the position. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0197. [Scenario] Reconciliation

**Question.** On 2026-04-22 the grain mismatch case has header count 500 and detail or target count 120. Header amount is 900000.00 and the compared amount is 900000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 380 (header 500 minus compared count 120). The amount difference is 0.00 (header 900000.00 minus compared amount 900000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case grain mismatch: Source is one row per trade. Target is one row per position after netting. Amounts tie by book and trade-level keys will not. I would put count difference 380 and amount difference 0.00 on the break summary for as-of 2026-04-22.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0198. [Scenario] Reconciliation

**Question.** For the grain mismatch incident on 2026-04-22, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Source is one row per trade. Target is one row per position after netting. Amounts tie by book and trade-level keys will not. The proof I require is: 500 trade_ids net to 120 position_ids. Book sums match. A trade-level anti-join shows hundreds of false misses. I tie that evidence to the count difference of 380 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for grain mismatch: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0199. [Practical] Automation

**Question.** What permanent control do you add after the grain mismatch incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: State the grain before comparing. Reconcile trades to the pre-net stage, and positions to the post-net stage. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-22 numbers at a small scale: count gap 380 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled grain mismatch uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Source is one row per trade. Target is one row per position after netting. Amounts tie by book and trade-level keys will not.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0200. [Scenario] Production support

**Question.** Support calls you about grain mismatch on as-of 2026-04-22. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-22 and not a shifted server date. I reproduce the count gap of 380 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Source is one row per trade. Target is one row per position after netting. Amounts tie by book and trade-level keys will not.

**Real example.** In the ticket I would write the proof line: 500 trade_ids net to 120 position_ids. Book sums match. A trade-level anti-join shows hundreds of false misses. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0201. [Practical] SQL

**Question.** For the grain mismatch case on 2026-04-22, what is the first SQL you run, and what result would confirm the count gap of 380?

**Answer.** I filter both sides to as_of_date 2026-04-22 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 380 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Source is one row per trade. Target is one row per position after netting. Amounts tie by book and trade-level keys will not.

**Real example.** A confirming result for grain mismatch matches this proof: 500 trade_ids net to 120 position_ids. Book sums match. A trade-level anti-join shows hundreds of false misses.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0202. [Practical] pandas

**Question.** How do you implement the grain mismatch check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 380 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Source is one row per trade. Target is one row per position after netting. Amounts tie by book and trade-level keys will not.

**Real example.** On a tiny fixture for grain mismatch, the expected evidence difference is count 380 and amount 0.00. Prevention to encode beside the test: State the grain before comparing. Reconcile trades to the pre-net stage, and positions to the post-net stage.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0203. [Senior] Market risk and controls

**Question.** The desk asks whether the grain mismatch issue on 2026-04-22 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 380 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Source is one row per trade. Target is one row per position after netting. Amounts tie by book and trade-level keys will not.

**Real example.** Evidence I would put on the bridge call for grain mismatch: 500 trade_ids net to 120 position_ids. Book sums match. A trade-level anti-join shows hundreds of false misses. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0204. [Scenario] Reconciliation

**Question.** On 2026-04-23 the history included case has header count 300 and detail or target count 900. Header amount is 100000.00 and the compared amount is 340000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -600 (header 300 minus compared count 900). The amount difference is -240000.00 (header 100000.00 minus compared amount 340000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case history included: The target query omitted the as-of filter and pulled three dates. I would put count difference -600 and amount difference -240000.00 on the break summary for as-of 2026-04-23.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0205. [Scenario] Reconciliation

**Question.** For the history included incident on 2026-04-23, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The target query omitted the as-of filter and pulled three dates. The proof I require is: Target distinct as_of_date has three values. Filtering to 2026-04-23 makes the sums match. I tie that evidence to the count difference of -600 and the amount difference of -240000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for history included: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0206. [Practical] Automation

**Question.** What permanent control do you add after the history included incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Every reconcile query filters the business date on both sides. Review SQL for a missing predicate. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-23 numbers at a small scale: count gap -600 and amount gap -240000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled history included uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The target query omitted the as-of filter and pulled three dates.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0207. [Scenario] Production support

**Question.** Support calls you about history included on as-of 2026-04-23. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-23 and not a shifted server date. I reproduce the count gap of -600 and the amount gap of -240000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The target query omitted the as-of filter and pulled three dates.

**Real example.** In the ticket I would write the proof line: Target distinct as_of_date has three values. Filtering to 2026-04-23 makes the sums match. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0208. [Practical] SQL

**Question.** For the history included case on 2026-04-23, what is the first SQL you run, and what result would confirm the count gap of -600?

**Answer.** I filter both sides to as_of_date 2026-04-23 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -600 and the amount gap is -240000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The target query omitted the as-of filter and pulled three dates.

**Real example.** A confirming result for history included matches this proof: Target distinct as_of_date has three values. Filtering to 2026-04-23 makes the sums match.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0209. [Practical] pandas

**Question.** How do you implement the history included check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -600 and amount difference -240000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The target query omitted the as-of filter and pulled three dates.

**Real example.** On a tiny fixture for history included, the expected evidence difference is count -600 and amount -240000.00. Prevention to encode beside the test: Every reconcile query filters the business date on both sides. Review SQL for a missing predicate.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0210. [Senior] Market risk and controls

**Question.** The desk asks whether the history included issue on 2026-04-23 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -600 or the amount gap of -240000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The target query omitted the as-of filter and pulled three dates.

**Real example.** Evidence I would put on the bridge call for history included: Target distinct as_of_date has three values. Filtering to 2026-04-23 makes the sums match. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0211. [Scenario] Reconciliation

**Question.** On 2026-04-24 the leftover right only case has header count 300 and detail or target count 340. Header amount is 100000.00 and the compared amount is 118000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -40 (header 300 minus compared count 340). The amount difference is -18000.00 (header 100000.00 minus compared amount 118000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case leftover right only: Today's file is correct. Forty keys remain from a failed delete of the previous rerun. I would put count difference -40 and amount difference -18000.00 on the break summary for as-of 2026-04-24.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0212. [Scenario] Reconciliation

**Question.** For the leftover right only incident on 2026-04-24, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Today's file is correct. Forty keys remain from a failed delete of the previous rerun. The proof I require is: Those forty keys have load_ts from the earlier run_id and are absent from today's file. I tie that evidence to the count difference of -40 and the amount difference of -18000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for leftover right only: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0213. [Practical] Automation

**Question.** What permanent control do you add after the leftover right only incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Delete by as-of date before insert. The right-only set should be empty after a clean reload. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-24 numbers at a small scale: count gap -40 and amount gap -18000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled leftover right only uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Today's file is correct. Forty keys remain from a failed delete of the previous rerun.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0214. [Scenario] Production support

**Question.** Support calls you about leftover right only on as-of 2026-04-24. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-24 and not a shifted server date. I reproduce the count gap of -40 and the amount gap of -18000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Today's file is correct. Forty keys remain from a failed delete of the previous rerun.

**Real example.** In the ticket I would write the proof line: Those forty keys have load_ts from the earlier run_id and are absent from today's file. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0215. [Practical] SQL

**Question.** For the leftover right only case on 2026-04-24, what is the first SQL you run, and what result would confirm the count gap of -40?

**Answer.** I filter both sides to as_of_date 2026-04-24 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -40 and the amount gap is -18000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Today's file is correct. Forty keys remain from a failed delete of the previous rerun.

**Real example.** A confirming result for leftover right only matches this proof: Those forty keys have load_ts from the earlier run_id and are absent from today's file.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0216. [Practical] pandas

**Question.** How do you implement the leftover right only check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -40 and amount difference -18000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Today's file is correct. Forty keys remain from a failed delete of the previous rerun.

**Real example.** On a tiny fixture for leftover right only, the expected evidence difference is count -40 and amount -18000.00. Prevention to encode beside the test: Delete by as-of date before insert. The right-only set should be empty after a clean reload.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0217. [Senior] Market risk and controls

**Question.** The desk asks whether the leftover right only issue on 2026-04-24 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -40 or the amount gap of -18000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Today's file is correct. Forty keys remain from a failed delete of the previous rerun.

**Real example.** Evidence I would put on the bridge call for leftover right only: Those forty keys have load_ts from the earlier run_id and are absent from today's file. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0218. [Scenario] Reconciliation

**Question.** On 2026-04-27 the quantity null case has header count 60 and detail or target count 60. Header amount is 700000.00 and the compared amount is 700000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 60 minus compared count 60). The amount difference is 0.00 (header 700000.00 minus compared amount 700000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case quantity null: Notional ties. Twelve futures have a null quantity, which the model treats as zero exposure despite a non-zero notional. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-04-27.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0219. [Scenario] Reconciliation

**Question.** For the quantity null incident on 2026-04-27, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Notional ties. Twelve futures have a null quantity, which the model treats as zero exposure despite a non-zero notional. The proof I require is: COUNT of futures with quantity IS NULL is 12. Notional is populated. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for quantity null: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0220. [Practical] Automation

**Question.** What permanent control do you add after the quantity null incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: For products that need quantity, null quantity is a fail even when notional is present. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-27 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled quantity null uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Notional ties. Twelve futures have a null quantity, which the model treats as zero exposure despite a non-zero notional.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0221. [Scenario] Production support

**Question.** Support calls you about quantity null on as-of 2026-04-27. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-27 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Notional ties. Twelve futures have a null quantity, which the model treats as zero exposure despite a non-zero notional.

**Real example.** In the ticket I would write the proof line: COUNT of futures with quantity IS NULL is 12. Notional is populated. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0222. [Practical] SQL

**Question.** For the quantity null case on 2026-04-27, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-27 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Notional ties. Twelve futures have a null quantity, which the model treats as zero exposure despite a non-zero notional.

**Real example.** A confirming result for quantity null matches this proof: COUNT of futures with quantity IS NULL is 12. Notional is populated.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0223. [Practical] pandas

**Question.** How do you implement the quantity null check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Notional ties. Twelve futures have a null quantity, which the model treats as zero exposure despite a non-zero notional.

**Real example.** On a tiny fixture for quantity null, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: For products that need quantity, null quantity is a fail even when notional is present.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0224. [Senior] Market risk and controls

**Question.** The desk asks whether the quantity null issue on 2026-04-27 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Notional ties. Twelve futures have a null quantity, which the model treats as zero exposure despite a non-zero notional.

**Real example.** Evidence I would put on the bridge call for quantity null: COUNT of futures with quantity IS NULL is 12. Notional is populated. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0225. [Scenario] Reconciliation

**Question.** On 2026-04-28 the bond factor case has header count 25 and detail or target count 25. Header amount is 1000000.00 and the compared amount is 980000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 25 minus compared count 25). The amount difference is 20000.00 (header 1000000.00 minus compared amount 980000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case bond factor: Face notional matches. Risk used current face after a pool factor of 0.98. The check compared face to current face. I would put count difference 0 and amount difference 20000.00 on the break summary for as-of 2026-04-28.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0226. [Scenario] Reconciliation

**Question.** For the bond factor incident on 2026-04-28, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Face notional matches. Risk used current face after a pool factor of 0.98. The check compared face to current face. The proof I require is: factor is 0.98 and 1000000 * 0.98 = 980000. The spec says risk stores current face. I tie that evidence to the count difference of 0 and the amount difference of 20000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for bond factor: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0227. [Practical] Automation

**Question.** What permanent control do you add after the bond factor incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Name the amount field. Compare face to face or current to current. Store the factor on the evidence. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-28 numbers at a small scale: count gap 0 and amount gap 20000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled bond factor uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Face notional matches. Risk used current face after a pool factor of 0.98. The check compared face to current face.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0228. [Scenario] Production support

**Question.** Support calls you about bond factor on as-of 2026-04-28. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-28 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 20000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Face notional matches. Risk used current face after a pool factor of 0.98. The check compared face to current face.

**Real example.** In the ticket I would write the proof line: factor is 0.98 and 1000000 * 0.98 = 980000. The spec says risk stores current face. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0229. [Practical] SQL

**Question.** For the bond factor case on 2026-04-28, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-04-28 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 20000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Face notional matches. Risk used current face after a pool factor of 0.98. The check compared face to current face.

**Real example.** A confirming result for bond factor matches this proof: factor is 0.98 and 1000000 * 0.98 = 980000. The spec says risk stores current face.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0230. [Practical] pandas

**Question.** How do you implement the bond factor check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 20000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Face notional matches. Risk used current face after a pool factor of 0.98. The check compared face to current face.

**Real example.** On a tiny fixture for bond factor, the expected evidence difference is count 0 and amount 20000.00. Prevention to encode beside the test: Name the amount field. Compare face to face or current to current. Store the factor on the evidence.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0231. [Senior] Market risk and controls

**Question.** The desk asks whether the bond factor issue on 2026-04-28 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 20000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Face notional matches. Risk used current face after a pool factor of 0.98. The check compared face to current face.

**Real example.** Evidence I would put on the bridge call for bond factor: factor is 0.98 and 1000000 * 0.98 = 980000. The spec says risk stores current face. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0232. [Scenario] Reconciliation

**Question.** On 2026-04-29 the corporate action case has header count 10 and detail or target count 11. Header amount is 100000.00 and the compared amount is 150000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -1 (header 10 minus compared count 11). The amount difference is -50000.00 (header 100000.00 minus compared amount 150000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case corporate action: A stock split was applied and the original trade row was also kept, so one key appears twice with different notionals. I would put count difference -1 and amount difference -50000.00 on the break summary for as-of 2026-04-29.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0233. [Scenario] Reconciliation

**Question.** For the corporate action incident on 2026-04-29, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A stock split was applied and the original trade row was also kept, so one key appears twice with different notionals. The proof I require is: trade_id T-9 has two rows: pre-split and post-split. The event file shows a 1.5 split. I tie that evidence to the count difference of -1 and the amount difference of -50000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for corporate action: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0234. [Practical] Automation

**Question.** What permanent control do you add after the corporate action incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Define whether the snapshot replaces or adjusts. Uniqueness on the snapshot grain should fail until the old row is removed. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-29 numbers at a small scale: count gap -1 and amount gap -50000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled corporate action uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A stock split was applied and the original trade row was also kept, so one key appears twice with different notionals.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0235. [Scenario] Production support

**Question.** Support calls you about corporate action on as-of 2026-04-29. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-29 and not a shifted server date. I reproduce the count gap of -1 and the amount gap of -50000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A stock split was applied and the original trade row was also kept, so one key appears twice with different notionals.

**Real example.** In the ticket I would write the proof line: trade_id T-9 has two rows: pre-split and post-split. The event file shows a 1.5 split. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0236. [Practical] SQL

**Question.** For the corporate action case on 2026-04-29, what is the first SQL you run, and what result would confirm the count gap of -1?

**Answer.** I filter both sides to as_of_date 2026-04-29 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -1 and the amount gap is -50000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A stock split was applied and the original trade row was also kept, so one key appears twice with different notionals.

**Real example.** A confirming result for corporate action matches this proof: trade_id T-9 has two rows: pre-split and post-split. The event file shows a 1.5 split.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0237. [Practical] pandas

**Question.** How do you implement the corporate action check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -1 and amount difference -50000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A stock split was applied and the original trade row was also kept, so one key appears twice with different notionals.

**Real example.** On a tiny fixture for corporate action, the expected evidence difference is count -1 and amount -50000.00. Prevention to encode beside the test: Define whether the snapshot replaces or adjusts. Uniqueness on the snapshot grain should fail until the old row is removed.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0238. [Senior] Market risk and controls

**Question.** The desk asks whether the corporate action issue on 2026-04-29 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -1 or the amount gap of -50000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A stock split was applied and the original trade row was also kept, so one key appears twice with different notionals.

**Real example.** Evidence I would put on the bridge call for corporate action: trade_id T-9 has two rows: pre-split and post-split. The event file shows a 1.5 split. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0239. [Scenario] Reconciliation

**Question.** On 2026-04-30 the desk filter case has header count 5000 and detail or target count 4200. Header amount is 2000000.00 and the compared amount is 1700000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 800 (header 5000 minus compared count 4200). The amount difference is 300000.00 (header 2000000.00 minus compared amount 1700000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case desk filter: The mart load silently filtered out desk CREDIT. The official population definition includes that desk. I would put count difference 800 and amount difference 300000.00 on the break summary for as-of 2026-04-30.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0240. [Scenario] Reconciliation

**Question.** For the desk filter incident on 2026-04-30, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The mart load silently filtered out desk CREDIT. The official population definition includes that desk. The proof I require is: Source book_ids for CREDIT sum to 300000. Target has no CREDIT books. I tie that evidence to the count difference of 800 and the amount difference of 300000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for desk filter: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0241. [Practical] Automation

**Question.** What permanent control do you add after the desk filter incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Population filters belong in the spec and in the test. An unexplained desk drop fails the official run. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-04-30 numbers at a small scale: count gap 800 and amount gap 300000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled desk filter uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The mart load silently filtered out desk CREDIT. The official population definition includes that desk.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0242. [Scenario] Production support

**Question.** Support calls you about desk filter on as-of 2026-04-30. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-04-30 and not a shifted server date. I reproduce the count gap of 800 and the amount gap of 300000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The mart load silently filtered out desk CREDIT. The official population definition includes that desk.

**Real example.** In the ticket I would write the proof line: Source book_ids for CREDIT sum to 300000. Target has no CREDIT books. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0243. [Practical] SQL

**Question.** For the desk filter case on 2026-04-30, what is the first SQL you run, and what result would confirm the count gap of 800?

**Answer.** I filter both sides to as_of_date 2026-04-30 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 800 and the amount gap is 300000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The mart load silently filtered out desk CREDIT. The official population definition includes that desk.

**Real example.** A confirming result for desk filter matches this proof: Source book_ids for CREDIT sum to 300000. Target has no CREDIT books.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0244. [Practical] pandas

**Question.** How do you implement the desk filter check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 800 and amount difference 300000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The mart load silently filtered out desk CREDIT. The official population definition includes that desk.

**Real example.** On a tiny fixture for desk filter, the expected evidence difference is count 800 and amount 300000.00. Prevention to encode beside the test: Population filters belong in the spec and in the test. An unexplained desk drop fails the official run.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0245. [Senior] Market risk and controls

**Question.** The desk asks whether the desk filter issue on 2026-04-30 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 800 or the amount gap of 300000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The mart load silently filtered out desk CREDIT. The official population definition includes that desk.

**Real example.** Evidence I would put on the bridge call for desk filter: Source book_ids for CREDIT sum to 300000. Target has no CREDIT books. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0246. [Scenario] Reconciliation

**Question.** On 2026-05-01 the indicative labeled official case has header count 5000 and detail or target count 5000. Header amount is 2000000.00 and the compared amount is 1999000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 5000 minus compared count 5000). The amount difference is 1000.00 (header 2000000.00 minus compared amount 1999000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case indicative labeled official: A preview run with a known 1000.00 break was copied to the official folder without the indicative flag. I would put count difference 0 and amount difference 1000.00 on the break summary for as-of 2026-05-01.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0247. [Scenario] Reconciliation

**Question.** For the indicative labeled official incident on 2026-05-01, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A preview run with a known 1000.00 break was copied to the official folder without the indicative flag. The proof I require is: The file header says run_type=INDICATIVE and the publisher wrote it to the official table. I tie that evidence to the count difference of 0 and the amount difference of 1000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for indicative labeled official: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0248. [Practical] Automation

**Question.** What permanent control do you add after the indicative labeled official incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Separate output locations and stamp run_type. Official consumers reject a dataset that is not marked official. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-01 numbers at a small scale: count gap 0 and amount gap 1000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled indicative labeled official uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A preview run with a known 1000.00 break was copied to the official folder without the indicative flag.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0249. [Scenario] Production support

**Question.** Support calls you about indicative labeled official on as-of 2026-05-01. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-01 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 1000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A preview run with a known 1000.00 break was copied to the official folder without the indicative flag.

**Real example.** In the ticket I would write the proof line: The file header says run_type=INDICATIVE and the publisher wrote it to the official table. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0250. [Practical] SQL

**Question.** For the indicative labeled official case on 2026-05-01, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-01 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 1000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A preview run with a known 1000.00 break was copied to the official folder without the indicative flag.

**Real example.** A confirming result for indicative labeled official matches this proof: The file header says run_type=INDICATIVE and the publisher wrote it to the official table.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0251. [Practical] pandas

**Question.** How do you implement the indicative labeled official check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 1000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A preview run with a known 1000.00 break was copied to the official folder without the indicative flag.

**Real example.** On a tiny fixture for indicative labeled official, the expected evidence difference is count 0 and amount 1000.00. Prevention to encode beside the test: Separate output locations and stamp run_type. Official consumers reject a dataset that is not marked official.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0252. [Senior] Market risk and controls

**Question.** The desk asks whether the indicative labeled official issue on 2026-05-01 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 1000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A preview run with a known 1000.00 break was copied to the official folder without the indicative flag.

**Real example.** Evidence I would put on the bridge call for indicative labeled official: The file header says run_type=INDICATIVE and the publisher wrote it to the official table. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0253. [Scenario] Reconciliation

**Question.** On 2026-05-04 the disk full case has header count 7000 and detail or target count 7000. Header amount is 4100000.00 and the compared amount is 4100000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 7000 minus compared count 7000). The amount difference is 0.00 (header 4100000.00 minus compared amount 4100000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case disk full: The break extract could not be written because the volume was full. The job caught the error, logged nothing useful, and exited 0. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-05-04.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0254. [Scenario] Reconciliation

**Question.** For the disk full incident on 2026-05-04, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The break extract could not be written because the volume was full. The job caught the error, logged nothing useful, and exited 0. The proof I require is: df -h shows 100 percent on /data. The log ends at 'about to write breaks' and the process exit is 0. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for disk full: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0255. [Practical] Automation

**Question.** What permanent control do you add after the disk full incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Do not catch the write error and exit 0. Alert on disk usage before the batch window. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-04 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled disk full uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The break extract could not be written because the volume was full. The job caught the error, logged nothing useful, and exited 0.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0256. [Scenario] Production support

**Question.** Support calls you about disk full on as-of 2026-05-04. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-04 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The break extract could not be written because the volume was full. The job caught the error, logged nothing useful, and exited 0.

**Real example.** In the ticket I would write the proof line: df -h shows 100 percent on /data. The log ends at 'about to write breaks' and the process exit is 0. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0257. [Practical] SQL

**Question.** For the disk full case on 2026-05-04, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-04 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The break extract could not be written because the volume was full. The job caught the error, logged nothing useful, and exited 0.

**Real example.** A confirming result for disk full matches this proof: df -h shows 100 percent on /data. The log ends at 'about to write breaks' and the process exit is 0.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0258. [Practical] pandas

**Question.** How do you implement the disk full check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The break extract could not be written because the volume was full. The job caught the error, logged nothing useful, and exited 0.

**Real example.** On a tiny fixture for disk full, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Do not catch the write error and exit 0. Alert on disk usage before the batch window.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0259. [Senior] Market risk and controls

**Question.** The desk asks whether the disk full issue on 2026-05-04 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The break extract could not be written because the volume was full. The job caught the error, logged nothing useful, and exited 0.

**Real example.** Evidence I would put on the bridge call for disk full: df -h shows 100 percent on /data. The log ends at 'about to write breaks' and the process exit is 0. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0260. [Scenario] Reconciliation

**Question.** On 2026-05-05 the shared mutable default case has header count 3 and detail or target count 6. Header amount is 30.00 and the compared amount is 60.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -3 (header 3 minus compared count 6). The amount difference is -30.00 (header 30.00 minus compared amount 60.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case shared mutable default: A function default list accumulated breaks across as-of dates in one process. The second date inherited the first date's breaks. I would put count difference -3 and amount difference -30.00 on the break summary for as-of 2026-05-05.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0261. [Scenario] Reconciliation

**Question.** For the shared mutable default incident on 2026-05-05, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A function default list accumulated breaks across as-of dates in one process. The second date inherited the first date's breaks. The proof I require is: Calling the job for two dates in one Python process doubled the break count. A fresh process did not. I tie that evidence to the count difference of -3 and the amount difference of -30.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for shared mutable default: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0262. [Practical] Automation

**Question.** What permanent control do you add after the shared mutable default incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Use None as the default and create the list inside the function. Test two dates in one process. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-05 numbers at a small scale: count gap -3 and amount gap -30.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled shared mutable default uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A function default list accumulated breaks across as-of dates in one process. The second date inherited the first date's breaks.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0263. [Scenario] Production support

**Question.** Support calls you about shared mutable default on as-of 2026-05-05. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-05 and not a shifted server date. I reproduce the count gap of -3 and the amount gap of -30.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A function default list accumulated breaks across as-of dates in one process. The second date inherited the first date's breaks.

**Real example.** In the ticket I would write the proof line: Calling the job for two dates in one Python process doubled the break count. A fresh process did not. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0264. [Practical] SQL

**Question.** For the shared mutable default case on 2026-05-05, what is the first SQL you run, and what result would confirm the count gap of -3?

**Answer.** I filter both sides to as_of_date 2026-05-05 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -3 and the amount gap is -30.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A function default list accumulated breaks across as-of dates in one process. The second date inherited the first date's breaks.

**Real example.** A confirming result for shared mutable default matches this proof: Calling the job for two dates in one Python process doubled the break count. A fresh process did not.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0265. [Practical] pandas

**Question.** How do you implement the shared mutable default check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -3 and amount difference -30.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A function default list accumulated breaks across as-of dates in one process. The second date inherited the first date's breaks.

**Real example.** On a tiny fixture for shared mutable default, the expected evidence difference is count -3 and amount -30.00. Prevention to encode beside the test: Use None as the default and create the list inside the function. Test two dates in one process.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0266. [Senior] Market risk and controls

**Question.** The desk asks whether the shared mutable default issue on 2026-05-05 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -3 or the amount gap of -30.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A function default list accumulated breaks across as-of dates in one process. The second date inherited the first date's breaks.

**Real example.** Evidence I would put on the bridge call for shared mutable default: Calling the job for two dates in one Python process doubled the break count. A fresh process did not. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0267. [Scenario] Reconciliation

**Question.** On 2026-05-06 the sql not in null case has header count 100 and detail or target count 100. Header amount is 50000.00 and the compared amount is 50000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 100 minus compared count 100). The amount difference is 0.00 (header 50000.00 minus compared amount 50000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case sql not in null: The missing-key query used NOT IN. One target trade_id is null, so the query returned zero rows and hid 5 real misses. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-05-06.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0268. [Scenario] Reconciliation

**Question.** For the sql not in null incident on 2026-05-06, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The missing-key query used NOT IN. One target trade_id is null, so the query returned zero rows and hid 5 real misses. The proof I require is: SELECT trade_id FROM target includes one NULL. The NOT IN predicate therefore never returns true. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for sql not in null: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0269. [Practical] Automation

**Question.** What permanent control do you add after the sql not in null incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Use NOT EXISTS or EXCEPT. Ban NOT IN for nullable keys in code review. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-06 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled sql not in null uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The missing-key query used NOT IN. One target trade_id is null, so the query returned zero rows and hid 5 real misses.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0270. [Scenario] Production support

**Question.** Support calls you about sql not in null on as-of 2026-05-06. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-06 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The missing-key query used NOT IN. One target trade_id is null, so the query returned zero rows and hid 5 real misses.

**Real example.** In the ticket I would write the proof line: SELECT trade_id FROM target includes one NULL. The NOT IN predicate therefore never returns true. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0271. [Practical] SQL

**Question.** For the sql not in null case on 2026-05-06, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-06 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The missing-key query used NOT IN. One target trade_id is null, so the query returned zero rows and hid 5 real misses.

**Real example.** A confirming result for sql not in null matches this proof: SELECT trade_id FROM target includes one NULL. The NOT IN predicate therefore never returns true.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0272. [Practical] pandas

**Question.** How do you implement the sql not in null check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The missing-key query used NOT IN. One target trade_id is null, so the query returned zero rows and hid 5 real misses.

**Real example.** On a tiny fixture for sql not in null, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Use NOT EXISTS or EXCEPT. Ban NOT IN for nullable keys in code review.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0273. [Senior] Market risk and controls

**Question.** The desk asks whether the sql not in null issue on 2026-05-06 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The missing-key query used NOT IN. One target trade_id is null, so the query returned zero rows and hid 5 real misses.

**Real example.** Evidence I would put on the bridge call for sql not in null: SELECT trade_id FROM target includes one NULL. The NOT IN predicate therefore never returns true. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0274. [Scenario] Reconciliation

**Question.** On 2026-05-07 the where kills left join case has header count 100 and detail or target count 95. Header amount is 50000.00 and the compared amount is 47000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 5 (header 100 minus compared count 95). The amount difference is 3000.00 (header 50000.00 minus compared amount 47000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case where kills left join: A left join plus WHERE target.as_of_date = ... dropped the five unmatched source trades, so the analyst concluded nothing was missing. I would put count difference 5 and amount difference 3000.00 on the break summary for as-of 2026-05-07.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0275. [Scenario] Reconciliation

**Question.** For the where kills left join incident on 2026-05-07, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A left join plus WHERE target.as_of_date = ... dropped the five unmatched source trades, so the analyst concluded nothing was missing. The proof I require is: Moving the date predicate into ON returns the five source keys with null target amounts. I tie that evidence to the count difference of 5 and the amount difference of 3000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for where kills left join: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0276. [Practical] Automation

**Question.** What permanent control do you add after the where kills left join incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Code-review outer joins. A fixture with one missing key must return one row. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-07 numbers at a small scale: count gap 5 and amount gap 3000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled where kills left join uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A left join plus WHERE target.as_of_date = ... dropped the five unmatched source trades, so the analyst concluded nothing was missing.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0277. [Scenario] Production support

**Question.** Support calls you about where kills left join on as-of 2026-05-07. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-07 and not a shifted server date. I reproduce the count gap of 5 and the amount gap of 3000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A left join plus WHERE target.as_of_date = ... dropped the five unmatched source trades, so the analyst concluded nothing was missing.

**Real example.** In the ticket I would write the proof line: Moving the date predicate into ON returns the five source keys with null target amounts. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0278. [Practical] SQL

**Question.** For the where kills left join case on 2026-05-07, what is the first SQL you run, and what result would confirm the count gap of 5?

**Answer.** I filter both sides to as_of_date 2026-05-07 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 5 and the amount gap is 3000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A left join plus WHERE target.as_of_date = ... dropped the five unmatched source trades, so the analyst concluded nothing was missing.

**Real example.** A confirming result for where kills left join matches this proof: Moving the date predicate into ON returns the five source keys with null target amounts.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0279. [Practical] pandas

**Question.** How do you implement the where kills left join check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 5 and amount difference 3000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A left join plus WHERE target.as_of_date = ... dropped the five unmatched source trades, so the analyst concluded nothing was missing.

**Real example.** On a tiny fixture for where kills left join, the expected evidence difference is count 5 and amount 3000.00. Prevention to encode beside the test: Code-review outer joins. A fixture with one missing key must return one row.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0280. [Senior] Market risk and controls

**Question.** The desk asks whether the where kills left join issue on 2026-05-07 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 5 or the amount gap of 3000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A left join plus WHERE target.as_of_date = ... dropped the five unmatched source trades, so the analyst concluded nothing was missing.

**Real example.** Evidence I would put on the bridge call for where kills left join: Moving the date predicate into ON returns the five source keys with null target amounts. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0281. [Scenario] Reconciliation

**Question.** On 2026-05-08 the except hides duplicates case has header count 105 and detail or target count 100. Header amount is 53000.00 and the compared amount is 50000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 5 (header 105 minus compared count 100). The amount difference is 3000.00 (header 53000.00 minus compared amount 50000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case except hides duplicates: EXCEPT reported no missing keys because it compares distinct values. Five extra duplicate rows are invisible to EXCEPT. I would put count difference 5 and amount difference 3000.00 on the break summary for as-of 2026-05-08.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0282. [Scenario] Reconciliation

**Question.** For the except hides duplicates incident on 2026-05-08, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: EXCEPT reported no missing keys because it compares distinct values. Five extra duplicate rows are invisible to EXCEPT. The proof I require is: COUNT(*) minus COUNT(DISTINCT trade_id) is 5 on the source. EXCEPT returns empty. I tie that evidence to the count difference of 5 and the amount difference of 3000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for except hides duplicates: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0283. [Practical] Automation

**Question.** What permanent control do you add after the except hides duplicates incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Run a duplicate check before set difference. EXCEPT is not a row-count control. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-08 numbers at a small scale: count gap 5 and amount gap 3000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled except hides duplicates uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: EXCEPT reported no missing keys because it compares distinct values. Five extra duplicate rows are invisible to EXCEPT.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0284. [Scenario] Production support

**Question.** Support calls you about except hides duplicates on as-of 2026-05-08. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-08 and not a shifted server date. I reproduce the count gap of 5 and the amount gap of 3000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: EXCEPT reported no missing keys because it compares distinct values. Five extra duplicate rows are invisible to EXCEPT.

**Real example.** In the ticket I would write the proof line: COUNT(*) minus COUNT(DISTINCT trade_id) is 5 on the source. EXCEPT returns empty. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0285. [Practical] SQL

**Question.** For the except hides duplicates case on 2026-05-08, what is the first SQL you run, and what result would confirm the count gap of 5?

**Answer.** I filter both sides to as_of_date 2026-05-08 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 5 and the amount gap is 3000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: EXCEPT reported no missing keys because it compares distinct values. Five extra duplicate rows are invisible to EXCEPT.

**Real example.** A confirming result for except hides duplicates matches this proof: COUNT(*) minus COUNT(DISTINCT trade_id) is 5 on the source. EXCEPT returns empty.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0286. [Practical] pandas

**Question.** How do you implement the except hides duplicates check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 5 and amount difference 3000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: EXCEPT reported no missing keys because it compares distinct values. Five extra duplicate rows are invisible to EXCEPT.

**Real example.** On a tiny fixture for except hides duplicates, the expected evidence difference is count 5 and amount 3000.00. Prevention to encode beside the test: Run a duplicate check before set difference. EXCEPT is not a row-count control.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0287. [Senior] Market risk and controls

**Question.** The desk asks whether the except hides duplicates issue on 2026-05-08 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 5 or the amount gap of 3000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: EXCEPT reported no missing keys because it compares distinct values. Five extra duplicate rows are invisible to EXCEPT.

**Real example.** Evidence I would put on the bridge call for except hides duplicates: COUNT(*) minus COUNT(DISTINCT trade_id) is 5 on the source. EXCEPT returns empty. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0288. [Scenario] Reconciliation

**Question.** On 2026-05-11 the scd2 two currents case has header count 80 and detail or target count 81. Header amount is 90000.00 and the compared amount is 90500.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -1 (header 80 minus compared count 81). The amount difference is -500.00 (header 90000.00 minus compared amount 90500.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case scd2 two currents: An SCD2 load left two rows with is_current = 'Y' for one trade. The position builder summed both. I would put count difference -1 and amount difference -500.00 on the break summary for as-of 2026-05-11.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0289. [Scenario] Reconciliation

**Question.** For the scd2 two currents incident on 2026-05-11, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: An SCD2 load left two rows with is_current = 'Y' for one trade. The position builder summed both. The proof I require is: trade_id T-2 has two rows with null end_date. The effective ranges overlap. I tie that evidence to the count difference of -1 and the amount difference of -500.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for scd2 two currents: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0290. [Practical] Automation

**Question.** What permanent control do you add after the scd2 two currents incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Unique current row per business key. Test an update that closes the old row before inserting the new one. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-11 numbers at a small scale: count gap -1 and amount gap -500.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled scd2 two currents uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: An SCD2 load left two rows with is_current = 'Y' for one trade. The position builder summed both.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0291. [Scenario] Production support

**Question.** Support calls you about scd2 two currents on as-of 2026-05-11. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-11 and not a shifted server date. I reproduce the count gap of -1 and the amount gap of -500.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: An SCD2 load left two rows with is_current = 'Y' for one trade. The position builder summed both.

**Real example.** In the ticket I would write the proof line: trade_id T-2 has two rows with null end_date. The effective ranges overlap. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0292. [Practical] SQL

**Question.** For the scd2 two currents case on 2026-05-11, what is the first SQL you run, and what result would confirm the count gap of -1?

**Answer.** I filter both sides to as_of_date 2026-05-11 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -1 and the amount gap is -500.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: An SCD2 load left two rows with is_current = 'Y' for one trade. The position builder summed both.

**Real example.** A confirming result for scd2 two currents matches this proof: trade_id T-2 has two rows with null end_date. The effective ranges overlap.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0293. [Practical] pandas

**Question.** How do you implement the scd2 two currents check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -1 and amount difference -500.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: An SCD2 load left two rows with is_current = 'Y' for one trade. The position builder summed both.

**Real example.** On a tiny fixture for scd2 two currents, the expected evidence difference is count -1 and amount -500.00. Prevention to encode beside the test: Unique current row per business key. Test an update that closes the old row before inserting the new one.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0294. [Senior] Market risk and controls

**Question.** The desk asks whether the scd2 two currents issue on 2026-05-11 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -1 or the amount gap of -500.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: An SCD2 load left two rows with is_current = 'Y' for one trade. The position builder summed both.

**Real example.** Evidence I would put on the bridge call for scd2 two currents: trade_id T-2 has two rows with null end_date. The effective ranges overlap. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0295. [Scenario] Reconciliation

**Question.** On 2026-05-12 the surrogate key case has header count 80 and detail or target count 80. Header amount is 90000.00 and the compared amount is 90000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 80 minus compared count 80). The amount difference is 0.00 (header 90000.00 minus compared amount 90000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case surrogate key: The reconcile joined on a database identity column that is regenerated on each load, so every business row looked unmatched. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-05-12.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0296. [Scenario] Reconciliation

**Question.** For the surrogate key incident on 2026-05-12, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The reconcile joined on a database identity column that is regenerated on each load, so every business row looked unmatched. The proof I require is: Identity values differ across reloads while trade_id values match and amounts match. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for surrogate key: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0297. [Practical] Automation

**Question.** What permanent control do you add after the surrogate key incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Join on the business key. Surrogate keys are for storage, not for source-to-target proof. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-12 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled surrogate key uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The reconcile joined on a database identity column that is regenerated on each load, so every business row looked unmatched.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0298. [Scenario] Production support

**Question.** Support calls you about surrogate key on as-of 2026-05-12. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-12 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The reconcile joined on a database identity column that is regenerated on each load, so every business row looked unmatched.

**Real example.** In the ticket I would write the proof line: Identity values differ across reloads while trade_id values match and amounts match. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0299. [Practical] SQL

**Question.** For the surrogate key case on 2026-05-12, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-12 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The reconcile joined on a database identity column that is regenerated on each load, so every business row looked unmatched.

**Real example.** A confirming result for surrogate key matches this proof: Identity values differ across reloads while trade_id values match and amounts match.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0300. [Practical] pandas

**Question.** How do you implement the surrogate key check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The reconcile joined on a database identity column that is regenerated on each load, so every business row looked unmatched.

**Real example.** On a tiny fixture for surrogate key, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Join on the business key. Surrogate keys are for storage, not for source-to-target proof.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0301. [Senior] Market risk and controls

**Question.** The desk asks whether the surrogate key issue on 2026-05-12 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The reconcile joined on a database identity column that is regenerated on each load, so every business row looked unmatched.

**Real example.** Evidence I would put on the bridge call for surrogate key: Identity values differ across reloads while trade_id values match and amounts match. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0302. [Scenario] Reconciliation

**Question.** On 2026-05-13 the thousands separator case has header count 4 and detail or target count 4. Header amount is 2500000.00 and the compared amount is 2500.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 4 minus compared count 4). The amount difference is 2497500.00 (header 2500000.00 minus compared amount 2500.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case thousands separator: The file contains 2,500,000. A parser stopped at the comma and stored 2.5 thousand, or rejected the rest. I would put count difference 0 and amount difference 2497500.00 on the break summary for as-of 2026-05-13.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0303. [Scenario] Reconciliation

**Question.** For the thousands separator incident on 2026-05-13, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The file contains 2,500,000. A parser stopped at the comma and stored 2.5 thousand, or rejected the rest. The proof I require is: Raw text is '2,500,000.00'. The loaded value is 2500. I tie that evidence to the count difference of 0 and the amount difference of 2497500.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for thousands separator: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0304. [Practical] Automation

**Question.** What permanent control do you add after the thousands separator incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reject thousands separators or strip them in a documented parser. Test one formatted amount. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-13 numbers at a small scale: count gap 0 and amount gap 2497500.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled thousands separator uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The file contains 2,500,000. A parser stopped at the comma and stored 2.5 thousand, or rejected the rest.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0305. [Scenario] Production support

**Question.** Support calls you about thousands separator on as-of 2026-05-13. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-13 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 2497500.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The file contains 2,500,000. A parser stopped at the comma and stored 2.5 thousand, or rejected the rest.

**Real example.** In the ticket I would write the proof line: Raw text is '2,500,000.00'. The loaded value is 2500. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0306. [Practical] SQL

**Question.** For the thousands separator case on 2026-05-13, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-13 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 2497500.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The file contains 2,500,000. A parser stopped at the comma and stored 2.5 thousand, or rejected the rest.

**Real example.** A confirming result for thousands separator matches this proof: Raw text is '2,500,000.00'. The loaded value is 2500.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0307. [Practical] pandas

**Question.** How do you implement the thousands separator check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 2497500.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The file contains 2,500,000. A parser stopped at the comma and stored 2.5 thousand, or rejected the rest.

**Real example.** On a tiny fixture for thousands separator, the expected evidence difference is count 0 and amount 2497500.00. Prevention to encode beside the test: Reject thousands separators or strip them in a documented parser. Test one formatted amount.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0308. [Senior] Market risk and controls

**Question.** The desk asks whether the thousands separator issue on 2026-05-13 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 2497500.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The file contains 2,500,000. A parser stopped at the comma and stored 2.5 thousand, or rejected the rest.

**Real example.** Evidence I would put on the bridge call for thousands separator: Raw text is '2,500,000.00'. The loaded value is 2500. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0309. [Scenario] Reconciliation

**Question.** On 2026-05-14 the scientific csv case has header count 2 and detail or target count 2. Header amount is 1234567890123.00 and the compared amount is 1234567890120.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is 3.00 (header 1234567890123.00 minus compared amount 1234567890120.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case scientific csv: A large notional was written in scientific notation and re-read as a float, losing dollars. I would put count difference 0 and amount difference 3.00 on the break summary for as-of 2026-05-14.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0310. [Scenario] Reconciliation

**Question.** For the scientific csv incident on 2026-05-14, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A large notional was written in scientific notation and re-read as a float, losing dollars. The proof I require is: The cell text is 1.234567890123E+12. Decimal from that float is already rounded. I tie that evidence to the count difference of 0 and the amount difference of 3.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for scientific csv: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0311. [Practical] Automation

**Question.** What permanent control do you add after the scientific csv incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Write decimals as plain text. Read them into Decimal before any float cast. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-14 numbers at a small scale: count gap 0 and amount gap 3.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled scientific csv uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A large notional was written in scientific notation and re-read as a float, losing dollars.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0312. [Scenario] Production support

**Question.** Support calls you about scientific csv on as-of 2026-05-14. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-14 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 3.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A large notional was written in scientific notation and re-read as a float, losing dollars.

**Real example.** In the ticket I would write the proof line: The cell text is 1.234567890123E+12. Decimal from that float is already rounded. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0313. [Practical] SQL

**Question.** For the scientific csv case on 2026-05-14, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-14 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 3.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A large notional was written in scientific notation and re-read as a float, losing dollars.

**Real example.** A confirming result for scientific csv matches this proof: The cell text is 1.234567890123E+12. Decimal from that float is already rounded.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0314. [Practical] pandas

**Question.** How do you implement the scientific csv check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 3.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A large notional was written in scientific notation and re-read as a float, losing dollars.

**Real example.** On a tiny fixture for scientific csv, the expected evidence difference is count 0 and amount 3.00. Prevention to encode beside the test: Write decimals as plain text. Read them into Decimal before any float cast.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0315. [Senior] Market risk and controls

**Question.** The desk asks whether the scientific csv issue on 2026-05-14 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 3.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A large notional was written in scientific notation and re-read as a float, losing dollars.

**Real example.** Evidence I would put on the bridge call for scientific csv: The cell text is 1.234567890123E+12. Decimal from that float is already rounded. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0316. [Scenario] Reconciliation

**Question.** On 2026-05-15 the restatement case has header count 20 and detail or target count 19. Header amount is 40000.00 and the compared amount is 38000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 20 minus compared count 19). The amount difference is 2000.00 (header 40000.00 minus compared amount 38000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case restatement: A late trade for Friday arrived Monday. The spec says restate Friday. Monday's job only loaded Monday, so Friday stays short. I would put count difference 1 and amount difference 2000.00 on the break summary for as-of 2026-05-15.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0317. [Scenario] Reconciliation

**Question.** For the restatement incident on 2026-05-15, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A late trade for Friday arrived Monday. The spec says restate Friday. Monday's job only loaded Monday, so Friday stays short. The proof I require is: The late file has as_of_date 2026-05-15 and arrival_date 2026-05-18. Friday's mart was not reopened. I tie that evidence to the count difference of 1 and the amount difference of 2000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for restatement: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0318. [Practical] Automation

**Question.** What permanent control do you add after the restatement incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Encode the restatement rule. A late file with an older as-of date triggers a rerun of that date. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-15 numbers at a small scale: count gap 1 and amount gap 2000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled restatement uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A late trade for Friday arrived Monday. The spec says restate Friday. Monday's job only loaded Monday, so Friday stays short.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0319. [Scenario] Production support

**Question.** Support calls you about restatement on as-of 2026-05-15. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-15 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 2000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A late trade for Friday arrived Monday. The spec says restate Friday. Monday's job only loaded Monday, so Friday stays short.

**Real example.** In the ticket I would write the proof line: The late file has as_of_date 2026-05-15 and arrival_date 2026-05-18. Friday's mart was not reopened. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0320. [Practical] SQL

**Question.** For the restatement case on 2026-05-15, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-05-15 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 2000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A late trade for Friday arrived Monday. The spec says restate Friday. Monday's job only loaded Monday, so Friday stays short.

**Real example.** A confirming result for restatement matches this proof: The late file has as_of_date 2026-05-15 and arrival_date 2026-05-18. Friday's mart was not reopened.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0321. [Practical] pandas

**Question.** How do you implement the restatement check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 2000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A late trade for Friday arrived Monday. The spec says restate Friday. Monday's job only loaded Monday, so Friday stays short.

**Real example.** On a tiny fixture for restatement, the expected evidence difference is count 1 and amount 2000.00. Prevention to encode beside the test: Encode the restatement rule. A late file with an older as-of date triggers a rerun of that date.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0322. [Senior] Market risk and controls

**Question.** The desk asks whether the restatement issue on 2026-05-15 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 2000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A late trade for Friday arrived Monday. The spec says restate Friday. Monday's job only loaded Monday, so Friday stays short.

**Real example.** Evidence I would put on the bridge call for restatement: The late file has as_of_date 2026-05-15 and arrival_date 2026-05-18. Friday's mart was not reopened. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0323. [Scenario] Reconciliation

**Question.** On 2026-05-18 the offsetting trades case has header count 6 and detail or target count 6. Header amount is 0.00 and the compared amount is 0.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 6 minus compared count 6). The amount difference is 0.00 (header 0.00 minus compared amount 0.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case offsetting trades: Book notional is zero on both sides. One side has a +1000 and a -1000 on the wrong trade ids, so the book ties and the keys are wrong. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-05-18.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0324. [Scenario] Reconciliation

**Question.** For the offsetting trades incident on 2026-05-18, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Book notional is zero on both sides. One side has a +1000 and a -1000 on the wrong trade ids, so the book ties and the keys are wrong. The proof I require is: Key-level compare shows two mismatches of 1000 and -1000. The book sum is zero. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for offsetting trades: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0325. [Practical] Automation

**Question.** What permanent control do you add after the offsetting trades incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Always keep a key-level check. A zero book total is not evidence that the trades are right. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-18 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled offsetting trades uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Book notional is zero on both sides. One side has a +1000 and a -1000 on the wrong trade ids, so the book ties and the keys are wrong.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0326. [Scenario] Production support

**Question.** Support calls you about offsetting trades on as-of 2026-05-18. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-18 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Book notional is zero on both sides. One side has a +1000 and a -1000 on the wrong trade ids, so the book ties and the keys are wrong.

**Real example.** In the ticket I would write the proof line: Key-level compare shows two mismatches of 1000 and -1000. The book sum is zero. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0327. [Practical] SQL

**Question.** For the offsetting trades case on 2026-05-18, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-18 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Book notional is zero on both sides. One side has a +1000 and a -1000 on the wrong trade ids, so the book ties and the keys are wrong.

**Real example.** A confirming result for offsetting trades matches this proof: Key-level compare shows two mismatches of 1000 and -1000. The book sum is zero.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0328. [Practical] pandas

**Question.** How do you implement the offsetting trades check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Book notional is zero on both sides. One side has a +1000 and a -1000 on the wrong trade ids, so the book ties and the keys are wrong.

**Real example.** On a tiny fixture for offsetting trades, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Always keep a key-level check. A zero book total is not evidence that the trades are right.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0329. [Senior] Market risk and controls

**Question.** The desk asks whether the offsetting trades issue on 2026-05-18 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Book notional is zero on both sides. One side has a +1000 and a -1000 on the wrong trade ids, so the book ties and the keys are wrong.

**Real example.** Evidence I would put on the bridge call for offsetting trades: Key-level compare shows two mismatches of 1000 and -1000. The book sum is zero. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0330. [Scenario] Reconciliation

**Question.** On 2026-05-19 the duplicate header case has header count 1000 and detail or target count 1001. Header amount is 300000.00 and the compared amount is 300000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -1 (header 1000 minus compared count 1001). The amount difference is 0.00 (header 300000.00 minus compared amount 300000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case duplicate header: A concatenated file repeated the header in the middle. That row failed numeric parsing and was skipped, while one real row was also dropped. I would put count difference -1 and amount difference 0.00 on the break summary for as-of 2026-05-19.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0331. [Scenario] Reconciliation

**Question.** For the duplicate header incident on 2026-05-19, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A concatenated file repeated the header in the middle. That row failed numeric parsing and was skipped, while one real row was also dropped. The proof I require is: Line 500 is 'trade_id,book_id,notional'. The skip count is 1 and a real reject also exists. I tie that evidence to the count difference of -1 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for duplicate header: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0332. [Practical] Automation

**Question.** What permanent control do you add after the duplicate header incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reject unexpected header rows. Do not skip bad lines quietly. Tie skips to the count break. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-19 numbers at a small scale: count gap -1 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled duplicate header uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A concatenated file repeated the header in the middle. That row failed numeric parsing and was skipped, while one real row was also dropped.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0333. [Scenario] Production support

**Question.** Support calls you about duplicate header on as-of 2026-05-19. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-19 and not a shifted server date. I reproduce the count gap of -1 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A concatenated file repeated the header in the middle. That row failed numeric parsing and was skipped, while one real row was also dropped.

**Real example.** In the ticket I would write the proof line: Line 500 is 'trade_id,book_id,notional'. The skip count is 1 and a real reject also exists. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0334. [Practical] SQL

**Question.** For the duplicate header case on 2026-05-19, what is the first SQL you run, and what result would confirm the count gap of -1?

**Answer.** I filter both sides to as_of_date 2026-05-19 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -1 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A concatenated file repeated the header in the middle. That row failed numeric parsing and was skipped, while one real row was also dropped.

**Real example.** A confirming result for duplicate header matches this proof: Line 500 is 'trade_id,book_id,notional'. The skip count is 1 and a real reject also exists.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0335. [Practical] pandas

**Question.** How do you implement the duplicate header check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -1 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A concatenated file repeated the header in the middle. That row failed numeric parsing and was skipped, while one real row was also dropped.

**Real example.** On a tiny fixture for duplicate header, the expected evidence difference is count -1 and amount 0.00. Prevention to encode beside the test: Reject unexpected header rows. Do not skip bad lines quietly. Tie skips to the count break.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0336. [Senior] Market risk and controls

**Question.** The desk asks whether the duplicate header issue on 2026-05-19 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -1 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A concatenated file repeated the header in the middle. That row failed numeric parsing and was skipped, while one real row was also dropped.

**Real example.** Evidence I would put on the bridge call for duplicate header: Line 500 is 'trade_id,book_id,notional'. The skip count is 1 and a real reject also exists. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0337. [Scenario] Reconciliation

**Question.** On 2026-05-20 the wrong tolerance hides a key case has header count 10 and detail or target count 9. Header amount is 10000.00 and the compared amount is 9999.50. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 10 minus compared count 9). The amount difference is 0.50 (header 10000.00 minus compared amount 9999.50). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case wrong tolerance hides a key: Someone set the tolerance to 1000 so a missing 500.00 trade plus noise would pass a single aggregated compare. I would put count difference 1 and amount difference 0.50 on the break summary for as-of 2026-05-20.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0338. [Scenario] Reconciliation

**Question.** For the wrong tolerance hides a key incident on 2026-05-20, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Someone set the tolerance to 1000 so a missing 500.00 trade plus noise would pass a single aggregated compare. The proof I require is: Key T-10 is absent. The amount gap is 0.50 on matched rows plus 500.00 for the missing key. A 1000 tolerance on the total would pass. I tie that evidence to the count difference of 1 and the amount difference of 0.50. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for wrong tolerance hides a key: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0339. [Practical] Automation

**Question.** What permanent control do you add after the wrong tolerance hides a key incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Tolerance applies to matched amounts. Missing keys fail regardless of size. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-20 numbers at a small scale: count gap 1 and amount gap 0.50. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled wrong tolerance hides a key uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Someone set the tolerance to 1000 so a missing 500.00 trade plus noise would pass a single aggregated compare.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0340. [Scenario] Production support

**Question.** Support calls you about wrong tolerance hides a key on as-of 2026-05-20. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-20 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 0.50 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Someone set the tolerance to 1000 so a missing 500.00 trade plus noise would pass a single aggregated compare.

**Real example.** In the ticket I would write the proof line: Key T-10 is absent. The amount gap is 0.50 on matched rows plus 500.00 for the missing key. A 1000 tolerance on the total would pass. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0341. [Practical] SQL

**Question.** For the wrong tolerance hides a key case on 2026-05-20, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-05-20 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 0.50. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Someone set the tolerance to 1000 so a missing 500.00 trade plus noise would pass a single aggregated compare.

**Real example.** A confirming result for wrong tolerance hides a key matches this proof: Key T-10 is absent. The amount gap is 0.50 on matched rows plus 500.00 for the missing key. A 1000 tolerance on the total would pass.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0342. [Practical] pandas

**Question.** How do you implement the wrong tolerance hides a key check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 0.50. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Someone set the tolerance to 1000 so a missing 500.00 trade plus noise would pass a single aggregated compare.

**Real example.** On a tiny fixture for wrong tolerance hides a key, the expected evidence difference is count 1 and amount 0.50. Prevention to encode beside the test: Tolerance applies to matched amounts. Missing keys fail regardless of size.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0343. [Senior] Market risk and controls

**Question.** The desk asks whether the wrong tolerance hides a key issue on 2026-05-20 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 0.50 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Someone set the tolerance to 1000 so a missing 500.00 trade plus noise would pass a single aggregated compare.

**Real example.** Evidence I would put on the bridge call for wrong tolerance hides a key: Key T-10 is absent. The amount gap is 0.50 on matched rows plus 500.00 for the missing key. A 1000 tolerance on the total would pass. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0344. [Scenario] Reconciliation

**Question.** On 2026-05-21 the na string to zero case has header count 8 and detail or target count 8. Header amount is 800.00 and the compared amount is 500.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 8 minus compared count 8). The amount difference is 300.00 (header 800.00 minus compared amount 500.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case na string to zero: Three cells contain 'NA'. A custom reader converted unknown strings to zero and the sum dropped by 300. I would put count difference 0 and amount difference 300.00 on the break summary for as-of 2026-05-21.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0345. [Scenario] Reconciliation

**Question.** For the na string to zero incident on 2026-05-21, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Three cells contain 'NA'. A custom reader converted unknown strings to zero and the sum dropped by 300. The proof I require is: Raw values are NA, NA, NA on trades whose source-system amounts are 100 each. I tie that evidence to the count difference of 0 and the amount difference of 300.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for na string to zero: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0346. [Practical] Automation

**Question.** What permanent control do you add after the na string to zero incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Parse NA as null and fail the null-amount rule. Never coerce a bad token to zero. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-21 numbers at a small scale: count gap 0 and amount gap 300.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled na string to zero uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Three cells contain 'NA'. A custom reader converted unknown strings to zero and the sum dropped by 300.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0347. [Scenario] Production support

**Question.** Support calls you about na string to zero on as-of 2026-05-21. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-21 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 300.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Three cells contain 'NA'. A custom reader converted unknown strings to zero and the sum dropped by 300.

**Real example.** In the ticket I would write the proof line: Raw values are NA, NA, NA on trades whose source-system amounts are 100 each. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0348. [Practical] SQL

**Question.** For the na string to zero case on 2026-05-21, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-21 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 300.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Three cells contain 'NA'. A custom reader converted unknown strings to zero and the sum dropped by 300.

**Real example.** A confirming result for na string to zero matches this proof: Raw values are NA, NA, NA on trades whose source-system amounts are 100 each.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0349. [Practical] pandas

**Question.** How do you implement the na string to zero check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 300.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Three cells contain 'NA'. A custom reader converted unknown strings to zero and the sum dropped by 300.

**Real example.** On a tiny fixture for na string to zero, the expected evidence difference is count 0 and amount 300.00. Prevention to encode beside the test: Parse NA as null and fail the null-amount rule. Never coerce a bad token to zero.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0350. [Senior] Market risk and controls

**Question.** The desk asks whether the na string to zero issue on 2026-05-21 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 300.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Three cells contain 'NA'. A custom reader converted unknown strings to zero and the sum dropped by 300.

**Real example.** Evidence I would put on the bridge call for na string to zero: Raw values are NA, NA, NA on trades whose source-system amounts are 100 each. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0351. [Scenario] Reconciliation

**Question.** On 2026-05-22 the int cast overflow case has header count 1 and detail or target count 1. Header amount is 3000000000.00 and the compared amount is -1294967296.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1 minus compared count 1). The amount difference is 4294967296.00 (header 3000000000.00 minus compared amount -1294967296.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case int cast overflow: A 32-bit integer cast overflowed a notional above 2.1 billion. I would put count difference 0 and amount difference 4294967296.00 on the break summary for as-of 2026-05-22.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0352. [Scenario] Reconciliation

**Question.** For the int cast overflow incident on 2026-05-22, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A 32-bit integer cast overflowed a notional above 2.1 billion. The proof I require is: The source text is 3000000000. The loaded integer wrapped. I tie that evidence to the count difference of 0 and the amount difference of 4294967296.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for int cast overflow: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0353. [Practical] Automation

**Question.** What permanent control do you add after the int cast overflow incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Use a decimal or 64-bit type that can hold the contract maximum. Test a value above 2**31-1. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-22 numbers at a small scale: count gap 0 and amount gap 4294967296.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled int cast overflow uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A 32-bit integer cast overflowed a notional above 2.1 billion.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0354. [Scenario] Production support

**Question.** Support calls you about int cast overflow on as-of 2026-05-22. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-22 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 4294967296.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A 32-bit integer cast overflowed a notional above 2.1 billion.

**Real example.** In the ticket I would write the proof line: The source text is 3000000000. The loaded integer wrapped. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0355. [Practical] SQL

**Question.** For the int cast overflow case on 2026-05-22, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-22 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 4294967296.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A 32-bit integer cast overflowed a notional above 2.1 billion.

**Real example.** A confirming result for int cast overflow matches this proof: The source text is 3000000000. The loaded integer wrapped.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0356. [Practical] pandas

**Question.** How do you implement the int cast overflow check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 4294967296.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A 32-bit integer cast overflowed a notional above 2.1 billion.

**Real example.** On a tiny fixture for int cast overflow, the expected evidence difference is count 0 and amount 4294967296.00. Prevention to encode beside the test: Use a decimal or 64-bit type that can hold the contract maximum. Test a value above 2**31-1.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0357. [Senior] Market risk and controls

**Question.** The desk asks whether the int cast overflow issue on 2026-05-22 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 4294967296.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A 32-bit integer cast overflowed a notional above 2.1 billion.

**Real example.** Evidence I would put on the bridge call for int cast overflow: The source text is 3000000000. The loaded integer wrapped. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0358. [Scenario] Reconciliation

**Question.** On 2026-05-26 the two officials case has header count 100 and detail or target count 100. Header amount is 75000.00 and the compared amount is 75000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 100 minus compared count 100). The amount difference is 0.00 (header 75000.00 minus compared amount 75000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case two officials: Two official runs exist for one as-of date. Consumers can read either, and they disagree on a corrected trade. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-05-26.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0359. [Scenario] Reconciliation

**Question.** For the two officials incident on 2026-05-26, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Two official runs exist for one as-of date. Consumers can read either, and they disagree on a corrected trade. The proof I require is: run_id A and run_id B both have status official. Trade T-1 notional differs. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for two officials: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0360. [Practical] Automation

**Question.** What permanent control do you add after the two officials incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Publish one official run_id. Later corrections supersede, they do not create a second official. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-26 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled two officials uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Two official runs exist for one as-of date. Consumers can read either, and they disagree on a corrected trade.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0361. [Scenario] Production support

**Question.** Support calls you about two officials on as-of 2026-05-26. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-26 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Two official runs exist for one as-of date. Consumers can read either, and they disagree on a corrected trade.

**Real example.** In the ticket I would write the proof line: run_id A and run_id B both have status official. Trade T-1 notional differs. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0362. [Practical] SQL

**Question.** For the two officials case on 2026-05-26, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-26 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Two official runs exist for one as-of date. Consumers can read either, and they disagree on a corrected trade.

**Real example.** A confirming result for two officials matches this proof: run_id A and run_id B both have status official. Trade T-1 notional differs.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0363. [Practical] pandas

**Question.** How do you implement the two officials check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Two official runs exist for one as-of date. Consumers can read either, and they disagree on a corrected trade.

**Real example.** On a tiny fixture for two officials, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Publish one official run_id. Later corrections supersede, they do not create a second official.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0364. [Senior] Market risk and controls

**Question.** The desk asks whether the two officials issue on 2026-05-26 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Two official runs exist for one as-of date. Consumers can read either, and they disagree on a corrected trade.

**Real example.** Evidence I would put on the bridge call for two officials: run_id A and run_id B both have status official. Trade T-1 notional differs. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0365. [Scenario] Reconciliation

**Question.** On 2026-05-27 the child rows case has header count 10 and detail or target count 25. Header amount is 100000.00 and the compared amount is 100000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -15 (header 10 minus compared count 25). The amount difference is 0.00 (header 100000.00 minus compared amount 100000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case child rows: The source is 10 trades and the target exploded to 25 schedules. Amounts tie only after summing children. I would put count difference -15 and amount difference 0.00 on the break summary for as-of 2026-05-27.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0366. [Scenario] Reconciliation

**Question.** For the child rows incident on 2026-05-27, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The source is 10 trades and the target exploded to 25 schedules. Amounts tie only after summing children. The proof I require is: trade_id T-3 has 4 schedule rows. SUM of children equals the parent notional. I tie that evidence to the count difference of -15 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for child rows: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0367. [Practical] Automation

**Question.** What permanent control do you add after the child rows incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Document the parent-child grain. Reconcile the sum of children to the parent. Fail if a parent has no children. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-27 numbers at a small scale: count gap -15 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled child rows uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The source is 10 trades and the target exploded to 25 schedules. Amounts tie only after summing children.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0368. [Scenario] Production support

**Question.** Support calls you about child rows on as-of 2026-05-27. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-27 and not a shifted server date. I reproduce the count gap of -15 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The source is 10 trades and the target exploded to 25 schedules. Amounts tie only after summing children.

**Real example.** In the ticket I would write the proof line: trade_id T-3 has 4 schedule rows. SUM of children equals the parent notional. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0369. [Practical] SQL

**Question.** For the child rows case on 2026-05-27, what is the first SQL you run, and what result would confirm the count gap of -15?

**Answer.** I filter both sides to as_of_date 2026-05-27 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -15 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The source is 10 trades and the target exploded to 25 schedules. Amounts tie only after summing children.

**Real example.** A confirming result for child rows matches this proof: trade_id T-3 has 4 schedule rows. SUM of children equals the parent notional.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0370. [Practical] pandas

**Question.** How do you implement the child rows check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -15 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The source is 10 trades and the target exploded to 25 schedules. Amounts tie only after summing children.

**Real example.** On a tiny fixture for child rows, the expected evidence difference is count -15 and amount 0.00. Prevention to encode beside the test: Document the parent-child grain. Reconcile the sum of children to the parent. Fail if a parent has no children.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0371. [Senior] Market risk and controls

**Question.** The desk asks whether the child rows issue on 2026-05-27 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -15 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The source is 10 trades and the target exploded to 25 schedules. Amounts tie only after summing children.

**Real example.** Evidence I would put on the bridge call for child rows: trade_id T-3 has 4 schedule rows. SUM of children equals the parent notional. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0372. [Scenario] Reconciliation

**Question.** On 2026-05-28 the filter in python only case has header count 1000 and detail or target count 1000. Header amount is 400000.00 and the compared amount is 250000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1000 minus compared count 1000). The amount difference is 150000.00 (header 400000.00 minus compared amount 250000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case filter in python only: The SQL extract forgot the product filter that the Python check applied, so the database total includes products the control excluded. I would put count difference 0 and amount difference 150000.00 on the break summary for as-of 2026-05-28.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0373. [Scenario] Reconciliation

**Question.** For the filter in python only incident on 2026-05-28, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The SQL extract forgot the product filter that the Python check applied, so the database total includes products the control excluded. The proof I require is: Python filters product_type IN ('EQ'). The SQL sum includes OPT and EQ. I tie that evidence to the count difference of 0 and the amount difference of 150000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for filter in python only: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0374. [Practical] Automation

**Question.** What permanent control do you add after the filter in python only incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Put the population predicate in one shared definition. Log the predicate on the evidence. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-28 numbers at a small scale: count gap 0 and amount gap 150000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled filter in python only uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The SQL extract forgot the product filter that the Python check applied, so the database total includes products the control excluded.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0375. [Scenario] Production support

**Question.** Support calls you about filter in python only on as-of 2026-05-28. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-28 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 150000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The SQL extract forgot the product filter that the Python check applied, so the database total includes products the control excluded.

**Real example.** In the ticket I would write the proof line: Python filters product_type IN ('EQ'). The SQL sum includes OPT and EQ. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0376. [Practical] SQL

**Question.** For the filter in python only case on 2026-05-28, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-28 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 150000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The SQL extract forgot the product filter that the Python check applied, so the database total includes products the control excluded.

**Real example.** A confirming result for filter in python only matches this proof: Python filters product_type IN ('EQ'). The SQL sum includes OPT and EQ.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0377. [Practical] pandas

**Question.** How do you implement the filter in python only check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 150000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The SQL extract forgot the product filter that the Python check applied, so the database total includes products the control excluded.

**Real example.** On a tiny fixture for filter in python only, the expected evidence difference is count 0 and amount 150000.00. Prevention to encode beside the test: Put the population predicate in one shared definition. Log the predicate on the evidence.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0378. [Senior] Market risk and controls

**Question.** The desk asks whether the filter in python only issue on 2026-05-28 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 150000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The SQL extract forgot the product filter that the Python check applied, so the database total includes products the control excluded.

**Real example.** Evidence I would put on the bridge call for filter in python only: Python filters product_type IN ('EQ'). The SQL sum includes OPT and EQ. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0379. [Scenario] Reconciliation

**Question.** On 2026-05-29 the clock skew case has header count 5 and detail or target count 5. Header amount is 15000.00 and the compared amount is 15000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 5 minus compared count 5). The amount difference is 0.00 (header 15000.00 minus compared amount 15000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case clock skew: Amounts tie. The file arrival timestamp is after the job start timestamp because the app server clock is five minutes fast, so the audit looks impossible. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-05-29.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0380. [Scenario] Reconciliation

**Question.** For the clock skew incident on 2026-05-29, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Amounts tie. The file arrival timestamp is after the job start timestamp because the app server clock is five minutes fast, so the audit looks impossible. The proof I require is: load start is 01:00:00 and file mtime is 01:03:00. NTP offset on the app host is about 5 minutes. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for clock skew: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0381. [Practical] Automation

**Question.** What permanent control do you add after the clock skew incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Use one time source in the audit. Do not debug data by comparing clocks from two unsynced hosts. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-05-29 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled clock skew uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Amounts tie. The file arrival timestamp is after the job start timestamp because the app server clock is five minutes fast, so the audit looks impossible.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0382. [Scenario] Production support

**Question.** Support calls you about clock skew on as-of 2026-05-29. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-05-29 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Amounts tie. The file arrival timestamp is after the job start timestamp because the app server clock is five minutes fast, so the audit looks impossible.

**Real example.** In the ticket I would write the proof line: load start is 01:00:00 and file mtime is 01:03:00. NTP offset on the app host is about 5 minutes. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0383. [Practical] SQL

**Question.** For the clock skew case on 2026-05-29, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-05-29 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Amounts tie. The file arrival timestamp is after the job start timestamp because the app server clock is five minutes fast, so the audit looks impossible.

**Real example.** A confirming result for clock skew matches this proof: load start is 01:00:00 and file mtime is 01:03:00. NTP offset on the app host is about 5 minutes.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0384. [Practical] pandas

**Question.** How do you implement the clock skew check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Amounts tie. The file arrival timestamp is after the job start timestamp because the app server clock is five minutes fast, so the audit looks impossible.

**Real example.** On a tiny fixture for clock skew, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Use one time source in the audit. Do not debug data by comparing clocks from two unsynced hosts.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0385. [Senior] Market risk and controls

**Question.** The desk asks whether the clock skew issue on 2026-05-29 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Amounts tie. The file arrival timestamp is after the job start timestamp because the app server clock is five minutes fast, so the audit looks impossible.

**Real example.** Evidence I would put on the bridge call for clock skew: load start is 01:00:00 and file mtime is 01:03:00. NTP offset on the app host is about 5 minutes. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0386. [Scenario] Reconciliation

**Question.** On 2026-06-01 the sample not population case has header count 10000 and detail or target count 100. Header amount is 5000000.00 and the compared amount is 48000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 9900 (header 10000 minus compared count 100). The amount difference is 4952000.00 (header 5000000.00 minus compared amount 48000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case sample not population: A test compared a 100-row sample to the full file and reported a huge break. The sample was not the population. I would put count difference 9900 and amount difference 4952000.00 on the break summary for as-of 2026-06-01.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0387. [Scenario] Reconciliation

**Question.** For the sample not population incident on 2026-06-01, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A test compared a 100-row sample to the full file and reported a huge break. The sample was not the population. The proof I require is: The target extract has a LIMIT 100 that was copied from a notebook. I tie that evidence to the count difference of 9900 and the amount difference of 4952000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for sample not population: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0388. [Practical] Automation

**Question.** What permanent control do you add after the sample not population incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Production checks use the full population or a documented partition. LIMIT belongs in exploration, not in the control. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-01 numbers at a small scale: count gap 9900 and amount gap 4952000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled sample not population uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A test compared a 100-row sample to the full file and reported a huge break. The sample was not the population.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0389. [Scenario] Production support

**Question.** Support calls you about sample not population on as-of 2026-06-01. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-01 and not a shifted server date. I reproduce the count gap of 9900 and the amount gap of 4952000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A test compared a 100-row sample to the full file and reported a huge break. The sample was not the population.

**Real example.** In the ticket I would write the proof line: The target extract has a LIMIT 100 that was copied from a notebook. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0390. [Practical] SQL

**Question.** For the sample not population case on 2026-06-01, what is the first SQL you run, and what result would confirm the count gap of 9900?

**Answer.** I filter both sides to as_of_date 2026-06-01 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 9900 and the amount gap is 4952000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A test compared a 100-row sample to the full file and reported a huge break. The sample was not the population.

**Real example.** A confirming result for sample not population matches this proof: The target extract has a LIMIT 100 that was copied from a notebook.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0391. [Practical] pandas

**Question.** How do you implement the sample not population check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 9900 and amount difference 4952000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A test compared a 100-row sample to the full file and reported a huge break. The sample was not the population.

**Real example.** On a tiny fixture for sample not population, the expected evidence difference is count 9900 and amount 4952000.00. Prevention to encode beside the test: Production checks use the full population or a documented partition. LIMIT belongs in exploration, not in the control.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0392. [Senior] Market risk and controls

**Question.** The desk asks whether the sample not population issue on 2026-06-01 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 9900 or the amount gap of 4952000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A test compared a 100-row sample to the full file and reported a huge break. The sample was not the population.

**Real example.** Evidence I would put on the bridge call for sample not population: The target extract has a LIMIT 100 that was copied from a notebook. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0393. [Scenario] Reconciliation

**Question.** On 2026-06-02 the stale reject reused case has header count 200 and detail or target count 190. Header amount is 20000.00 and the compared amount is 19000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 10 (header 200 minus compared count 190). The amount difference is 1000.00 (header 20000.00 minus compared amount 19000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case stale reject reused: Today's reject file was not truncated. Yesterday's ten rejects remain and were added to today's explanation incorrectly. I would put count difference 10 and amount difference 1000.00 on the break summary for as-of 2026-06-02.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0394. [Scenario] Reconciliation

**Question.** For the stale reject reused incident on 2026-06-02, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Today's reject file was not truncated. Yesterday's ten rejects remain and were added to today's explanation incorrectly. The proof I require is: Reject rows have two as_of_date values. Yesterday's sum was reused in today's tie-out. I tie that evidence to the count difference of 10 and the amount difference of 1000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for stale reject reused: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0395. [Practical] Automation

**Question.** What permanent control do you add after the stale reject reused incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Write rejects by as-of date. Delete or partition that date at the start of the run. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-02 numbers at a small scale: count gap 10 and amount gap 1000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled stale reject reused uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Today's reject file was not truncated. Yesterday's ten rejects remain and were added to today's explanation incorrectly.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0396. [Scenario] Production support

**Question.** Support calls you about stale reject reused on as-of 2026-06-02. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-02 and not a shifted server date. I reproduce the count gap of 10 and the amount gap of 1000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Today's reject file was not truncated. Yesterday's ten rejects remain and were added to today's explanation incorrectly.

**Real example.** In the ticket I would write the proof line: Reject rows have two as_of_date values. Yesterday's sum was reused in today's tie-out. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0397. [Practical] SQL

**Question.** For the stale reject reused case on 2026-06-02, what is the first SQL you run, and what result would confirm the count gap of 10?

**Answer.** I filter both sides to as_of_date 2026-06-02 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 10 and the amount gap is 1000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Today's reject file was not truncated. Yesterday's ten rejects remain and were added to today's explanation incorrectly.

**Real example.** A confirming result for stale reject reused matches this proof: Reject rows have two as_of_date values. Yesterday's sum was reused in today's tie-out.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0398. [Practical] pandas

**Question.** How do you implement the stale reject reused check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 10 and amount difference 1000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Today's reject file was not truncated. Yesterday's ten rejects remain and were added to today's explanation incorrectly.

**Real example.** On a tiny fixture for stale reject reused, the expected evidence difference is count 10 and amount 1000.00. Prevention to encode beside the test: Write rejects by as-of date. Delete or partition that date at the start of the run.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0399. [Senior] Market risk and controls

**Question.** The desk asks whether the stale reject reused issue on 2026-06-02 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 10 or the amount gap of 1000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Today's reject file was not truncated. Yesterday's ten rejects remain and were added to today's explanation incorrectly.

**Real example.** Evidence I would put on the bridge call for stale reject reused: Reject rows have two as_of_date values. Yesterday's sum was reused in today's tie-out. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0400. [Scenario] Reconciliation

**Question.** On 2026-06-03 the hash mismatch only case has header count 30 and detail or target count 30. Header amount is 9000.00 and the compared amount is 9000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 30 minus compared count 30). The amount difference is 0.00 (header 9000.00 minus compared amount 9000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case hash mismatch only: Row counts and sums match. A row hash does not, because one non-amount attribute changed and the amount controls cannot see it. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-03.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0401. [Scenario] Reconciliation

**Question.** For the hash mismatch only incident on 2026-06-03, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Row counts and sums match. A row hash does not, because one non-amount attribute changed and the amount controls cannot see it. The proof I require is: trade_id T-4 currency is USD on source and US on target. Sums match. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for hash mismatch only: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0402. [Practical] Automation

**Question.** What permanent control do you add after the hash mismatch only incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Include agreed attributes in the hash or in an attribute compare. Amount tie-out is not full accuracy. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-03 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled hash mismatch only uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Row counts and sums match. A row hash does not, because one non-amount attribute changed and the amount controls cannot see it.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0403. [Scenario] Production support

**Question.** Support calls you about hash mismatch only on as-of 2026-06-03. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-03 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Row counts and sums match. A row hash does not, because one non-amount attribute changed and the amount controls cannot see it.

**Real example.** In the ticket I would write the proof line: trade_id T-4 currency is USD on source and US on target. Sums match. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0404. [Practical] SQL

**Question.** For the hash mismatch only case on 2026-06-03, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-03 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Row counts and sums match. A row hash does not, because one non-amount attribute changed and the amount controls cannot see it.

**Real example.** A confirming result for hash mismatch only matches this proof: trade_id T-4 currency is USD on source and US on target. Sums match.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0405. [Practical] pandas

**Question.** How do you implement the hash mismatch only check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Row counts and sums match. A row hash does not, because one non-amount attribute changed and the amount controls cannot see it.

**Real example.** On a tiny fixture for hash mismatch only, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Include agreed attributes in the hash or in an attribute compare. Amount tie-out is not full accuracy.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0406. [Senior] Market risk and controls

**Question.** The desk asks whether the hash mismatch only issue on 2026-06-03 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Row counts and sums match. A row hash does not, because one non-amount attribute changed and the amount controls cannot see it.

**Real example.** Evidence I would put on the bridge call for hash mismatch only: trade_id T-4 currency is USD on source and US on target. Sums match. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0407. [Scenario] Reconciliation

**Question.** On 2026-06-04 the duplicate across chunks case has header count 400000 and detail or target count 400000. Header amount is 8000000.00 and the compared amount is 8000000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 400000 minus compared count 400000). The amount difference is 0.00 (header 8000000.00 minus compared amount 8000000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case duplicate across chunks: A chunked duplicate check looked only inside each chunk. The same trade_id appeared in chunk 1 and chunk 9. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-04.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0408. [Scenario] Reconciliation

**Question.** For the duplicate across chunks incident on 2026-06-04, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A chunked duplicate check looked only inside each chunk. The same trade_id appeared in chunk 1 and chunk 9. The proof I require is: Each chunk is unique. A global GROUP BY shows trade_id T-77 twice. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for duplicate across chunks: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0409. [Practical] Automation

**Question.** What permanent control do you add after the duplicate across chunks incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Uniqueness is global for the as-of date. Chunked jobs need a key store or a database constraint. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-04 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled duplicate across chunks uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A chunked duplicate check looked only inside each chunk. The same trade_id appeared in chunk 1 and chunk 9.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0410. [Scenario] Production support

**Question.** Support calls you about duplicate across chunks on as-of 2026-06-04. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-04 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A chunked duplicate check looked only inside each chunk. The same trade_id appeared in chunk 1 and chunk 9.

**Real example.** In the ticket I would write the proof line: Each chunk is unique. A global GROUP BY shows trade_id T-77 twice. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0411. [Practical] SQL

**Question.** For the duplicate across chunks case on 2026-06-04, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-04 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A chunked duplicate check looked only inside each chunk. The same trade_id appeared in chunk 1 and chunk 9.

**Real example.** A confirming result for duplicate across chunks matches this proof: Each chunk is unique. A global GROUP BY shows trade_id T-77 twice.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0412. [Practical] pandas

**Question.** How do you implement the duplicate across chunks check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A chunked duplicate check looked only inside each chunk. The same trade_id appeared in chunk 1 and chunk 9.

**Real example.** On a tiny fixture for duplicate across chunks, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Uniqueness is global for the as-of date. Chunked jobs need a key store or a database constraint.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0413. [Senior] Market risk and controls

**Question.** The desk asks whether the duplicate across chunks issue on 2026-06-04 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A chunked duplicate check looked only inside each chunk. The same trade_id appeared in chunk 1 and chunk 9.

**Real example.** Evidence I would put on the bridge call for duplicate across chunks: Each chunk is unique. A global GROUP BY shows trade_id T-77 twice. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0414. [Scenario] Reconciliation

**Question.** On 2026-06-05 the manual excel adjustment case has header count 12 and detail or target count 12. Header amount is 4400.00 and the compared amount is 4500.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 12 minus compared count 12). The amount difference is -100.00 (header 4400.00 minus compared amount 4500.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case manual excel adjustment: An analyst overwrote a target cell in an extract and the control compared against the edited file, not the mart. I would put count difference 0 and amount difference -100.00 on the break summary for as-of 2026-06-05.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0415. [Scenario] Reconciliation

**Question.** For the manual excel adjustment incident on 2026-06-05, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: An analyst overwrote a target cell in an extract and the control compared against the edited file, not the mart. The proof I require is: The database value is 4400. The spreadsheet value is 4500 after a manual edit. I tie that evidence to the count difference of 0 and the amount difference of -100.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for manual excel adjustment: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0416. [Practical] Automation

**Question.** What permanent control do you add after the manual excel adjustment incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reconcile from the system of record. Treat spreadsheets as views, not as inputs, unless they are the contracted feed. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-05 numbers at a small scale: count gap 0 and amount gap -100.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled manual excel adjustment uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: An analyst overwrote a target cell in an extract and the control compared against the edited file, not the mart.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0417. [Scenario] Production support

**Question.** Support calls you about manual excel adjustment on as-of 2026-06-05. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-05 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of -100.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: An analyst overwrote a target cell in an extract and the control compared against the edited file, not the mart.

**Real example.** In the ticket I would write the proof line: The database value is 4400. The spreadsheet value is 4500 after a manual edit. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0418. [Practical] SQL

**Question.** For the manual excel adjustment case on 2026-06-05, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-05 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is -100.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: An analyst overwrote a target cell in an extract and the control compared against the edited file, not the mart.

**Real example.** A confirming result for manual excel adjustment matches this proof: The database value is 4400. The spreadsheet value is 4500 after a manual edit.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0419. [Practical] pandas

**Question.** How do you implement the manual excel adjustment check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference -100.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: An analyst overwrote a target cell in an extract and the control compared against the edited file, not the mart.

**Real example.** On a tiny fixture for manual excel adjustment, the expected evidence difference is count 0 and amount -100.00. Prevention to encode beside the test: Reconcile from the system of record. Treat spreadsheets as views, not as inputs, unless they are the contracted feed.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0420. [Senior] Market risk and controls

**Question.** The desk asks whether the manual excel adjustment issue on 2026-06-05 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of -100.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: An analyst overwrote a target cell in an extract and the control compared against the edited file, not the mart.

**Real example.** Evidence I would put on the bridge call for manual excel adjustment: The database value is 4400. The spreadsheet value is 4500 after a manual edit. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0421. [Scenario] Reconciliation

**Question.** On 2026-06-08 the backfill today case has header count 70 and detail or target count 70. Header amount is 28000.00 and the compared amount is 28000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 70 minus compared count 70). The amount difference is 0.00 (header 28000.00 minus compared amount 28000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case backfill today: A backfill for March used date.today() inside one transform and stamped today's date on March rows. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-08.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0422. [Scenario] Reconciliation

**Question.** For the backfill today incident on 2026-06-08, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A backfill for March used date.today() inside one transform and stamped today's date on March rows. The proof I require is: Requested as-of is 2026-03-13. A subset of rows has as_of_date 2026-06-08. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for backfill today: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0423. [Practical] Automation

**Question.** What permanent control do you add after the backfill today incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Thread the business date through every function. Test a backfill date that is not today. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-08 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled backfill today uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A backfill for March used date.today() inside one transform and stamped today's date on March rows.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0424. [Scenario] Production support

**Question.** Support calls you about backfill today on as-of 2026-06-08. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-08 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A backfill for March used date.today() inside one transform and stamped today's date on March rows.

**Real example.** In the ticket I would write the proof line: Requested as-of is 2026-03-13. A subset of rows has as_of_date 2026-06-08. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0425. [Practical] SQL

**Question.** For the backfill today case on 2026-06-08, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-08 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A backfill for March used date.today() inside one transform and stamped today's date on March rows.

**Real example.** A confirming result for backfill today matches this proof: Requested as-of is 2026-03-13. A subset of rows has as_of_date 2026-06-08.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0426. [Practical] pandas

**Question.** How do you implement the backfill today check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A backfill for March used date.today() inside one transform and stamped today's date on March rows.

**Real example.** On a tiny fixture for backfill today, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Thread the business date through every function. Test a backfill date that is not today.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0427. [Senior] Market risk and controls

**Question.** The desk asks whether the backfill today issue on 2026-06-08 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A backfill for March used date.today() inside one transform and stamped today's date on March rows.

**Real example.** Evidence I would put on the bridge call for backfill today: Requested as-of is 2026-03-13. A subset of rows has as_of_date 2026-06-08. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0428. [Scenario] Reconciliation

**Question.** On 2026-06-09 the environment path case has header count 70 and detail or target count 0. Header amount is 28000.00 and the compared amount is 0. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 70 (header 70 minus compared count 0). The amount difference is 28000.00 (header 28000.00 minus compared amount 0). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case environment path: Cron did not load the virtualenv. The job ran an old package that looked for a retired path and published an empty success. I would put count difference 70 and amount difference 28000.00 on the break summary for as-of 2026-06-09.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0429. [Scenario] Reconciliation

**Question.** For the environment path incident on 2026-06-09, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Cron did not load the virtualenv. The job ran an old package that looked for a retired path and published an empty success. The proof I require is: The interactive shell works. cron mail shows ModuleNotFoundError swallowed by a legacy except. I tie that evidence to the count difference of 70 and the amount difference of 28000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for environment path: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0430. [Practical] Automation

**Question.** What permanent control do you add after the environment path incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Set the environment in the wrapper. Remove the bare except. Fail on import or path errors. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-09 numbers at a small scale: count gap 70 and amount gap 28000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled environment path uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Cron did not load the virtualenv. The job ran an old package that looked for a retired path and published an empty success.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0431. [Scenario] Production support

**Question.** Support calls you about environment path on as-of 2026-06-09. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-09 and not a shifted server date. I reproduce the count gap of 70 and the amount gap of 28000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Cron did not load the virtualenv. The job ran an old package that looked for a retired path and published an empty success.

**Real example.** In the ticket I would write the proof line: The interactive shell works. cron mail shows ModuleNotFoundError swallowed by a legacy except. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0432. [Practical] SQL

**Question.** For the environment path case on 2026-06-09, what is the first SQL you run, and what result would confirm the count gap of 70?

**Answer.** I filter both sides to as_of_date 2026-06-09 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 70 and the amount gap is 28000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Cron did not load the virtualenv. The job ran an old package that looked for a retired path and published an empty success.

**Real example.** A confirming result for environment path matches this proof: The interactive shell works. cron mail shows ModuleNotFoundError swallowed by a legacy except.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0433. [Practical] pandas

**Question.** How do you implement the environment path check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 70 and amount difference 28000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Cron did not load the virtualenv. The job ran an old package that looked for a retired path and published an empty success.

**Real example.** On a tiny fixture for environment path, the expected evidence difference is count 70 and amount 28000.00. Prevention to encode beside the test: Set the environment in the wrapper. Remove the bare except. Fail on import or path errors.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0434. [Senior] Market risk and controls

**Question.** The desk asks whether the environment path issue on 2026-06-09 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 70 or the amount gap of 28000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Cron did not load the virtualenv. The job ran an old package that looked for a retired path and published an empty success.

**Real example.** Evidence I would put on the bridge call for environment path: The interactive shell works. cron mail shows ModuleNotFoundError swallowed by a legacy except. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0435. [Scenario] Reconciliation

**Question.** On 2026-06-10 the permission case has header count 70 and detail or target count 70. Header amount is 28000.00 and the compared amount is 28000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 70 minus compared count 70). The amount difference is 0.00 (header 28000.00 minus compared amount 28000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case permission: The data load worked. The evidence write failed because the break directory is not writable by the scheduler user. The exception was logged and ignored. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-10.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0436. [Scenario] Reconciliation

**Question.** For the permission incident on 2026-06-10, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The data load worked. The evidence write failed because the break directory is not writable by the scheduler user. The exception was logged and ignored. The proof I require is: ls -ld shows the directory owned by another group with mode 750. The job user is outside that group. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for permission: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0437. [Practical] Automation

**Question.** What permanent control do you add after the permission incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Grant the job user write on the evidence path. An evidence-write failure is a failed run. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-10 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled permission uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The data load worked. The evidence write failed because the break directory is not writable by the scheduler user. The exception was logged and ignored.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0438. [Scenario] Production support

**Question.** Support calls you about permission on as-of 2026-06-10. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-10 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The data load worked. The evidence write failed because the break directory is not writable by the scheduler user. The exception was logged and ignored.

**Real example.** In the ticket I would write the proof line: ls -ld shows the directory owned by another group with mode 750. The job user is outside that group. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0439. [Practical] SQL

**Question.** For the permission case on 2026-06-10, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-10 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The data load worked. The evidence write failed because the break directory is not writable by the scheduler user. The exception was logged and ignored.

**Real example.** A confirming result for permission matches this proof: ls -ld shows the directory owned by another group with mode 750. The job user is outside that group.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0440. [Practical] pandas

**Question.** How do you implement the permission check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The data load worked. The evidence write failed because the break directory is not writable by the scheduler user. The exception was logged and ignored.

**Real example.** On a tiny fixture for permission, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Grant the job user write on the evidence path. An evidence-write failure is a failed run.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0441. [Senior] Market risk and controls

**Question.** The desk asks whether the permission issue on 2026-06-10 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The data load worked. The evidence write failed because the break directory is not writable by the scheduler user. The exception was logged and ignored.

**Real example.** Evidence I would put on the bridge call for permission: ls -ld shows the directory owned by another group with mode 750. The job user is outside that group. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0442. [Scenario] Reconciliation

**Question.** On 2026-06-11 the alert fatigue case has header count 1000 and detail or target count 1000. Header amount is 100000.00 and the compared amount is 100000.40. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1000 minus compared count 1000). The amount difference is -0.40 (header 100000.00 minus compared amount 100000.40). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case alert fatigue: A one-cent tolerance was set to zero. Hundreds of FX rounding rows page the desk every night, and a real missing trade was missed in the noise. I would put count difference 0 and amount difference -0.40 on the break summary for as-of 2026-06-11.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0443. [Scenario] Reconciliation

**Question.** For the alert fatigue incident on 2026-06-11, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A one-cent tolerance was set to zero. Hundreds of FX rounding rows page the desk every night, and a real missing trade was missed in the noise. The proof I require is: 400 rows differ by 0.01. One trade_id is absent and was buried in the same alert. I tie that evidence to the count difference of 0 and the amount difference of -0.40. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for alert fatigue: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0444. [Practical] Automation

**Question.** What permanent control do you add after the alert fatigue incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Separate rounding warnings from key failures. Page on missing keys. Report penny residuals without paging. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-11 numbers at a small scale: count gap 0 and amount gap -0.40. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled alert fatigue uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A one-cent tolerance was set to zero. Hundreds of FX rounding rows page the desk every night, and a real missing trade was missed in the noise.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0445. [Scenario] Production support

**Question.** Support calls you about alert fatigue on as-of 2026-06-11. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-11 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of -0.40 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A one-cent tolerance was set to zero. Hundreds of FX rounding rows page the desk every night, and a real missing trade was missed in the noise.

**Real example.** In the ticket I would write the proof line: 400 rows differ by 0.01. One trade_id is absent and was buried in the same alert. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0446. [Practical] SQL

**Question.** For the alert fatigue case on 2026-06-11, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-11 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is -0.40. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A one-cent tolerance was set to zero. Hundreds of FX rounding rows page the desk every night, and a real missing trade was missed in the noise.

**Real example.** A confirming result for alert fatigue matches this proof: 400 rows differ by 0.01. One trade_id is absent and was buried in the same alert.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0447. [Practical] pandas

**Question.** How do you implement the alert fatigue check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference -0.40. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A one-cent tolerance was set to zero. Hundreds of FX rounding rows page the desk every night, and a real missing trade was missed in the noise.

**Real example.** On a tiny fixture for alert fatigue, the expected evidence difference is count 0 and amount -0.40. Prevention to encode beside the test: Separate rounding warnings from key failures. Page on missing keys. Report penny residuals without paging.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0448. [Senior] Market risk and controls

**Question.** The desk asks whether the alert fatigue issue on 2026-06-11 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of -0.40 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A one-cent tolerance was set to zero. Hundreds of FX rounding rows page the desk every night, and a real missing trade was missed in the noise.

**Real example.** Evidence I would put on the bridge call for alert fatigue: 400 rows differ by 0.01. One trade_id is absent and was buried in the same alert. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0449. [Scenario] Reconciliation

**Question.** On 2026-06-12 the corrected trade version case has header count 3 and detail or target count 3. Header amount is 3000.00 and the compared amount is 3100.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 3 minus compared count 3). The amount difference is -100.00 (header 3000.00 minus compared amount 3100.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case corrected trade version: The source sent version 1 and version 2 of the same trade. The mart kept version 1 because the order used arrival time instead of version number. I would put count difference 0 and amount difference -100.00 on the break summary for as-of 2026-06-12.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0450. [Scenario] Reconciliation

**Question.** For the corrected trade version incident on 2026-06-12, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The source sent version 1 and version 2 of the same trade. The mart kept version 1 because the order used arrival time instead of version number. The proof I require is: trade_id T-1 version 2 notional is 1100. The mart still has version 1 notional 1000. Version 2 arrived earlier and was overwritten by a replay of version 1. I tie that evidence to the count difference of 0 and the amount difference of -100.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for corrected trade version: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0451. [Practical] Automation

**Question.** What permanent control do you add after the corrected trade version incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Order by business version, not only by arrival time. Test an out-of-order replay. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-12 numbers at a small scale: count gap 0 and amount gap -100.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled corrected trade version uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The source sent version 1 and version 2 of the same trade. The mart kept version 1 because the order used arrival time instead of version number.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0452. [Scenario] Production support

**Question.** Support calls you about corrected trade version on as-of 2026-06-12. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-12 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of -100.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The source sent version 1 and version 2 of the same trade. The mart kept version 1 because the order used arrival time instead of version number.

**Real example.** In the ticket I would write the proof line: trade_id T-1 version 2 notional is 1100. The mart still has version 1 notional 1000. Version 2 arrived earlier and was overwritten by a replay of version 1. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0453. [Practical] SQL

**Question.** For the corrected trade version case on 2026-06-12, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-12 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is -100.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The source sent version 1 and version 2 of the same trade. The mart kept version 1 because the order used arrival time instead of version number.

**Real example.** A confirming result for corrected trade version matches this proof: trade_id T-1 version 2 notional is 1100. The mart still has version 1 notional 1000. Version 2 arrived earlier and was overwritten by a replay of version 1.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0454. [Practical] pandas

**Question.** How do you implement the corrected trade version check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference -100.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The source sent version 1 and version 2 of the same trade. The mart kept version 1 because the order used arrival time instead of version number.

**Real example.** On a tiny fixture for corrected trade version, the expected evidence difference is count 0 and amount -100.00. Prevention to encode beside the test: Order by business version, not only by arrival time. Test an out-of-order replay.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0455. [Senior] Market risk and controls

**Question.** The desk asks whether the corrected trade version issue on 2026-06-12 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of -100.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The source sent version 1 and version 2 of the same trade. The mart kept version 1 because the order used arrival time instead of version number.

**Real example.** Evidence I would put on the bridge call for corrected trade version: trade_id T-1 version 2 notional is 1100. The mart still has version 1 notional 1000. Version 2 arrived earlier and was overwritten by a replay of version 1. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0456. [Scenario] Reconciliation

**Question.** On 2026-06-15 the currency trim domain case has header count 9 and detail or target count 9. Header amount is 900.00 and the compared amount is 900.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 9 minus compared count 9). The amount difference is 0.00 (header 900.00 minus compared amount 900.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case currency trim domain: Currency 'USD ' failed the domain check after a join to a clean reference table, so those rows were dropped in one environment and kept in another. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-15.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0457. [Scenario] Reconciliation

**Question.** For the currency trim domain incident on 2026-06-15, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Currency 'USD ' failed the domain check after a join to a clean reference table, so those rows were dropped in one environment and kept in another. The proof I require is: The reference table has USD. The file has 'USD ' with a space. One loader trims and one does not. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for currency trim domain: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0458. [Practical] Automation

**Question.** What permanent control do you add after the currency trim domain incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Normalize before the domain check. Make both environments use the same function. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-15 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled currency trim domain uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Currency 'USD ' failed the domain check after a join to a clean reference table, so those rows were dropped in one environment and kept in another.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0459. [Scenario] Production support

**Question.** Support calls you about currency trim domain on as-of 2026-06-15. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-15 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Currency 'USD ' failed the domain check after a join to a clean reference table, so those rows were dropped in one environment and kept in another.

**Real example.** In the ticket I would write the proof line: The reference table has USD. The file has 'USD ' with a space. One loader trims and one does not. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0460. [Practical] SQL

**Question.** For the currency trim domain case on 2026-06-15, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-15 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Currency 'USD ' failed the domain check after a join to a clean reference table, so those rows were dropped in one environment and kept in another.

**Real example.** A confirming result for currency trim domain matches this proof: The reference table has USD. The file has 'USD ' with a space. One loader trims and one does not.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0461. [Practical] pandas

**Question.** How do you implement the currency trim domain check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Currency 'USD ' failed the domain check after a join to a clean reference table, so those rows were dropped in one environment and kept in another.

**Real example.** On a tiny fixture for currency trim domain, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Normalize before the domain check. Make both environments use the same function.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0462. [Senior] Market risk and controls

**Question.** The desk asks whether the currency trim domain issue on 2026-06-15 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Currency 'USD ' failed the domain check after a join to a clean reference table, so those rows were dropped in one environment and kept in another.

**Real example.** Evidence I would put on the bridge call for currency trim domain: The reference table has USD. The file has 'USD ' with a space. One loader trims and one does not. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0463. [Scenario] Reconciliation

**Question.** On 2026-06-16 the quantity sign case has header count 4 and detail or target count 4. Header amount is 4000.00 and the compared amount is 4000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 4 minus compared count 4). The amount difference is 0.00 (header 4000.00 minus compared amount 4000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case quantity sign: Notional is positive on both sides. Quantity is negative for a short on the source and positive on the target, so the exposure direction is wrong while notional ties. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-16.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0464. [Scenario] Reconciliation

**Question.** For the quantity sign incident on 2026-06-16, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Notional is positive on both sides. Quantity is negative for a short on the source and positive on the target, so the exposure direction is wrong while notional ties. The proof I require is: Trade T-8 quantity is -10 versus 10. Notional is 1000 on both. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for quantity sign: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0465. [Practical] Automation

**Question.** What permanent control do you add after the quantity sign incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reconcile the signed fields that carry direction, not only the unsigned money field. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-16 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled quantity sign uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Notional is positive on both sides. Quantity is negative for a short on the source and positive on the target, so the exposure direction is wrong while notional ties.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0466. [Scenario] Production support

**Question.** Support calls you about quantity sign on as-of 2026-06-16. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-16 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Notional is positive on both sides. Quantity is negative for a short on the source and positive on the target, so the exposure direction is wrong while notional ties.

**Real example.** In the ticket I would write the proof line: Trade T-8 quantity is -10 versus 10. Notional is 1000 on both. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0467. [Practical] SQL

**Question.** For the quantity sign case on 2026-06-16, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-16 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Notional is positive on both sides. Quantity is negative for a short on the source and positive on the target, so the exposure direction is wrong while notional ties.

**Real example.** A confirming result for quantity sign matches this proof: Trade T-8 quantity is -10 versus 10. Notional is 1000 on both.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0468. [Practical] pandas

**Question.** How do you implement the quantity sign check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Notional is positive on both sides. Quantity is negative for a short on the source and positive on the target, so the exposure direction is wrong while notional ties.

**Real example.** On a tiny fixture for quantity sign, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Reconcile the signed fields that carry direction, not only the unsigned money field.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0469. [Senior] Market risk and controls

**Question.** The desk asks whether the quantity sign issue on 2026-06-16 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Notional is positive on both sides. Quantity is negative for a short on the source and positive on the target, so the exposure direction is wrong while notional ties.

**Real example.** Evidence I would put on the bridge call for quantity sign: Trade T-8 quantity is -10 versus 10. Notional is 1000 on both. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0470. [Scenario] Reconciliation

**Question.** On 2026-06-17 the group by dropna case has header count 6 and detail or target count 6. Header amount is 600.00 and the compared amount is 500.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 6 minus compared count 6). The amount difference is 100.00 (header 600.00 minus compared amount 500.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case group by dropna: pandas groupby dropped a null book. The book control missed 100 of notional and the total looked unexplained. I would put count difference 0 and amount difference 100.00 on the break summary for as-of 2026-06-17.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0471. [Scenario] Reconciliation

**Question.** For the group by dropna incident on 2026-06-17, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: pandas groupby dropped a null book. The book control missed 100 of notional and the total looked unexplained. The proof I require is: groupby book_id without dropna=False omits one row of 100. The frame sum is 600. I tie that evidence to the count difference of 0 and the amount difference of 100.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for group by dropna: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0472. [Practical] Automation

**Question.** What permanent control do you add after the group by dropna incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Group with nulls included, or reject null books earlier. The group sum must equal the frame sum. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-17 numbers at a small scale: count gap 0 and amount gap 100.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled group by dropna uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: pandas groupby dropped a null book. The book control missed 100 of notional and the total looked unexplained.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0473. [Scenario] Production support

**Question.** Support calls you about group by dropna on as-of 2026-06-17. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-17 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 100.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: pandas groupby dropped a null book. The book control missed 100 of notional and the total looked unexplained.

**Real example.** In the ticket I would write the proof line: groupby book_id without dropna=False omits one row of 100. The frame sum is 600. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0474. [Practical] SQL

**Question.** For the group by dropna case on 2026-06-17, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-17 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 100.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: pandas groupby dropped a null book. The book control missed 100 of notional and the total looked unexplained.

**Real example.** A confirming result for group by dropna matches this proof: groupby book_id without dropna=False omits one row of 100. The frame sum is 600.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0475. [Practical] pandas

**Question.** How do you implement the group by dropna check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 100.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: pandas groupby dropped a null book. The book control missed 100 of notional and the total looked unexplained.

**Real example.** On a tiny fixture for group by dropna, the expected evidence difference is count 0 and amount 100.00. Prevention to encode beside the test: Group with nulls included, or reject null books earlier. The group sum must equal the frame sum.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0476. [Senior] Market risk and controls

**Question.** The desk asks whether the group by dropna issue on 2026-06-17 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 100.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: pandas groupby dropped a null book. The book control missed 100 of notional and the total looked unexplained.

**Real example.** Evidence I would put on the bridge call for group by dropna: groupby book_id without dropna=False omits one row of 100. The frame sum is 600. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0477. [Scenario] Reconciliation

**Question.** On 2026-06-18 the index alignment case has header count 2 and detail or target count 2. Header amount is 15.00 and the compared amount is 15.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is 0.00 (header 15.00 minus compared amount 15.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case index alignment: Two Series were subtracted after different sorts. Alignment by index produced nulls and a false break. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-18.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0478. [Scenario] Reconciliation

**Question.** For the index alignment incident on 2026-06-18, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Two Series were subtracted after different sorts. Alignment by index produced nulls and a false break. The proof I require is: Source index is trade T2 then T1. Target index is T1 then T2. A positional subtract looked wrong. An index-aligned subtract is zero. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for index alignment: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0479. [Practical] Automation

**Question.** What permanent control do you add after the index alignment incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Compare columns inside one merged frame with a unique key. Do not subtract positional Series. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-18 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled index alignment uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Two Series were subtracted after different sorts. Alignment by index produced nulls and a false break.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0480. [Scenario] Production support

**Question.** Support calls you about index alignment on as-of 2026-06-18. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-18 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Two Series were subtracted after different sorts. Alignment by index produced nulls and a false break.

**Real example.** In the ticket I would write the proof line: Source index is trade T2 then T1. Target index is T1 then T2. A positional subtract looked wrong. An index-aligned subtract is zero. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0481. [Practical] SQL

**Question.** For the index alignment case on 2026-06-18, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-18 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Two Series were subtracted after different sorts. Alignment by index produced nulls and a false break.

**Real example.** A confirming result for index alignment matches this proof: Source index is trade T2 then T1. Target index is T1 then T2. A positional subtract looked wrong. An index-aligned subtract is zero.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0482. [Practical] pandas

**Question.** How do you implement the index alignment check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Two Series were subtracted after different sorts. Alignment by index produced nulls and a false break.

**Real example.** On a tiny fixture for index alignment, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Compare columns inside one merged frame with a unique key. Do not subtract positional Series.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0483. [Senior] Market risk and controls

**Question.** The desk asks whether the index alignment issue on 2026-06-18 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Two Series were subtracted after different sorts. Alignment by index produced nulls and a false break.

**Real example.** Evidence I would put on the bridge call for index alignment: Source index is trade T2 then T1. Target index is T1 then T2. A positional subtract looked wrong. An index-aligned subtract is zero. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0484. [Scenario] Reconciliation

**Question.** On 2026-06-19 the copy on write surprise case has header count 5 and detail or target count 5. Header amount is 50.00 and the compared amount is 50.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 5 minus compared count 5). The amount difference is 0.00 (header 50.00 minus compared amount 50.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case copy on write surprise: A filtered frame was updated with chained assignment. The break file was written from the original frame and did not contain the correction. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-19.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0485. [Scenario] Reconciliation

**Question.** For the copy on write surprise incident on 2026-06-19, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A filtered frame was updated with chained assignment. The break file was written from the original frame and did not contain the correction. The proof I require is: df[df.currency=='USD']['notional'] = ... warned and the CSV still had the old notional. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for copy on write surprise: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0486. [Practical] Automation

**Question.** What permanent control do you add after the copy on write surprise incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Assign with loc on the frame you intend to save. Test that the written file contains the change. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-19 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled copy on write surprise uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A filtered frame was updated with chained assignment. The break file was written from the original frame and did not contain the correction.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0487. [Scenario] Production support

**Question.** Support calls you about copy on write surprise on as-of 2026-06-19. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-19 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A filtered frame was updated with chained assignment. The break file was written from the original frame and did not contain the correction.

**Real example.** In the ticket I would write the proof line: df[df.currency=='USD']['notional'] = ... warned and the CSV still had the old notional. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0488. [Practical] SQL

**Question.** For the copy on write surprise case on 2026-06-19, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-19 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A filtered frame was updated with chained assignment. The break file was written from the original frame and did not contain the correction.

**Real example.** A confirming result for copy on write surprise matches this proof: df[df.currency=='USD']['notional'] = ... warned and the CSV still had the old notional.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0489. [Practical] pandas

**Question.** How do you implement the copy on write surprise check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A filtered frame was updated with chained assignment. The break file was written from the original frame and did not contain the correction.

**Real example.** On a tiny fixture for copy on write surprise, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Assign with loc on the frame you intend to save. Test that the written file contains the change.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0490. [Senior] Market risk and controls

**Question.** The desk asks whether the copy on write surprise issue on 2026-06-19 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A filtered frame was updated with chained assignment. The break file was written from the original frame and did not contain the correction.

**Real example.** Evidence I would put on the bridge call for copy on write surprise: df[df.currency=='USD']['notional'] = ... warned and the CSV still had the old notional. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0491. [Scenario] Reconciliation

**Question.** On 2026-06-22 the parameter sniff case has header count 1000 and detail or target count 1000. Header amount is 1000.00 and the compared amount is 1000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1000 minus compared count 1000). The amount difference is 0.00 (header 1000.00 minus compared amount 1000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case parameter sniff: An investigation query without the as-of predicate scanned the whole mart during the batch and the load timed out. The data was fine. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-22.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0492. [Scenario] Reconciliation

**Question.** For the parameter sniff incident on 2026-06-22, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: An investigation query without the as-of predicate scanned the whole mart during the batch and the load timed out. The data was fine. The proof I require is: The explain plan shows a scan of 400 million rows. Adding as_of_date uses the date key and returns in seconds. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for parameter sniff: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0493. [Practical] Automation

**Question.** What permanent control do you add after the parameter sniff incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Teach the reconcile query to filter the date first. Do not run unbounded extracts during the batch window. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-22 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled parameter sniff uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: An investigation query without the as-of predicate scanned the whole mart during the batch and the load timed out. The data was fine.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0494. [Scenario] Production support

**Question.** Support calls you about parameter sniff on as-of 2026-06-22. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-22 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: An investigation query without the as-of predicate scanned the whole mart during the batch and the load timed out. The data was fine.

**Real example.** In the ticket I would write the proof line: The explain plan shows a scan of 400 million rows. Adding as_of_date uses the date key and returns in seconds. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0495. [Practical] SQL

**Question.** For the parameter sniff case on 2026-06-22, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-22 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: An investigation query without the as-of predicate scanned the whole mart during the batch and the load timed out. The data was fine.

**Real example.** A confirming result for parameter sniff matches this proof: The explain plan shows a scan of 400 million rows. Adding as_of_date uses the date key and returns in seconds.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0496. [Practical] pandas

**Question.** How do you implement the parameter sniff check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: An investigation query without the as-of predicate scanned the whole mart during the batch and the load timed out. The data was fine.

**Real example.** On a tiny fixture for parameter sniff, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Teach the reconcile query to filter the date first. Do not run unbounded extracts during the batch window.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0497. [Senior] Market risk and controls

**Question.** The desk asks whether the parameter sniff issue on 2026-06-22 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: An investigation query without the as-of predicate scanned the whole mart during the batch and the load timed out. The data was fine.

**Real example.** Evidence I would put on the bridge call for parameter sniff: The explain plan shows a scan of 400 million rows. Adding as_of_date uses the date key and returns in seconds. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0498. [Scenario] Reconciliation

**Question.** On 2026-06-23 the secret in log case has header count 10 and detail or target count 10. Header amount is 100.00 and the compared amount is 100.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 10 minus compared count 10). The amount difference is 0.00 (header 100.00 minus compared amount 100.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case secret in log: A connection error logged the full SQLAlchemy URL, including the password. The data check itself had passed. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-23.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0499. [Scenario] Reconciliation

**Question.** For the secret in log incident on 2026-06-23, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A connection error logged the full SQLAlchemy URL, including the password. The data check itself had passed. The proof I require is: The traceback contains user:password@host. The break count is zero. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for secret in log: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0500. [Practical] Automation

**Question.** What permanent control do you add after the secret in log incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Log the host and database name only. Rotate the credential. Add a test or review rule that the log formatter redacts URLs. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-23 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled secret in log uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A connection error logged the full SQLAlchemy URL, including the password. The data check itself had passed.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0501. [Scenario] Production support

**Question.** Support calls you about secret in log on as-of 2026-06-23. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-23 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A connection error logged the full SQLAlchemy URL, including the password. The data check itself had passed.

**Real example.** In the ticket I would write the proof line: The traceback contains user:password@host. The break count is zero. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0502. [Practical] SQL

**Question.** For the secret in log case on 2026-06-23, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-23 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A connection error logged the full SQLAlchemy URL, including the password. The data check itself had passed.

**Real example.** A confirming result for secret in log matches this proof: The traceback contains user:password@host. The break count is zero.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0503. [Practical] pandas

**Question.** How do you implement the secret in log check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A connection error logged the full SQLAlchemy URL, including the password. The data check itself had passed.

**Real example.** On a tiny fixture for secret in log, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Log the host and database name only. Rotate the credential. Add a test or review rule that the log formatter redacts URLs.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0504. [Senior] Market risk and controls

**Question.** The desk asks whether the secret in log issue on 2026-06-23 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A connection error logged the full SQLAlchemy URL, including the password. The data check itself had passed.

**Real example.** Evidence I would put on the bridge call for secret in log: The traceback contains user:password@host. The break count is zero. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0505. [Scenario] Reconciliation

**Question.** On 2026-06-24 the uat prod mix case has header count 10 and detail or target count 10000. Header amount is 100.00 and the compared amount is 8000000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -9990 (header 10 minus compared count 10000). The amount difference is -7999900.00 (header 100.00 minus compared amount 8000000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case uat prod mix: A UAT config pointed at the production mart. A delete-then-insert for a test date was aimed at production and was stopped only by a permission error. I would put count difference -9990 and amount difference -7999900.00 on the break summary for as-of 2026-06-24.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0506. [Scenario] Reconciliation

**Question.** For the uat prod mix incident on 2026-06-24, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A UAT config pointed at the production mart. A delete-then-insert for a test date was aimed at production and was stopped only by a permission error. The proof I require is: The config host is the production server. The as-of date is a test date that also exists in production history. I tie that evidence to the count difference of -9990 and the amount difference of -7999900.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for uat prod mix: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0507. [Practical] Automation

**Question.** What permanent control do you add after the uat prod mix incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Separate config by environment. The production writer is not available from a laptop. Use a guard that refuses a delete unless the environment name matches. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-24 numbers at a small scale: count gap -9990 and amount gap -7999900.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled uat prod mix uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A UAT config pointed at the production mart. A delete-then-insert for a test date was aimed at production and was stopped only by a permission error.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0508. [Scenario] Production support

**Question.** Support calls you about uat prod mix on as-of 2026-06-24. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-24 and not a shifted server date. I reproduce the count gap of -9990 and the amount gap of -7999900.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A UAT config pointed at the production mart. A delete-then-insert for a test date was aimed at production and was stopped only by a permission error.

**Real example.** In the ticket I would write the proof line: The config host is the production server. The as-of date is a test date that also exists in production history. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0509. [Practical] SQL

**Question.** For the uat prod mix case on 2026-06-24, what is the first SQL you run, and what result would confirm the count gap of -9990?

**Answer.** I filter both sides to as_of_date 2026-06-24 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -9990 and the amount gap is -7999900.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A UAT config pointed at the production mart. A delete-then-insert for a test date was aimed at production and was stopped only by a permission error.

**Real example.** A confirming result for uat prod mix matches this proof: The config host is the production server. The as-of date is a test date that also exists in production history.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0510. [Practical] pandas

**Question.** How do you implement the uat prod mix check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -9990 and amount difference -7999900.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A UAT config pointed at the production mart. A delete-then-insert for a test date was aimed at production and was stopped only by a permission error.

**Real example.** On a tiny fixture for uat prod mix, the expected evidence difference is count -9990 and amount -7999900.00. Prevention to encode beside the test: Separate config by environment. The production writer is not available from a laptop. Use a guard that refuses a delete unless the environment name matches.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0511. [Senior] Market risk and controls

**Question.** The desk asks whether the uat prod mix issue on 2026-06-24 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -9990 or the amount gap of -7999900.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A UAT config pointed at the production mart. A delete-then-insert for a test date was aimed at production and was stopped only by a permission error.

**Real example.** Evidence I would put on the bridge call for uat prod mix: The config host is the production server. The as-of date is a test date that also exists in production history. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0512. [Scenario] Reconciliation

**Question.** On 2026-06-27 the weekend as-of case has header count 0 and detail or target count 0. Header amount is 0.00 and the compared amount is 0.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 0 minus compared count 0). The amount difference is 0.00 (header 0.00 minus compared amount 0.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case weekend as-of: Someone scheduled the official job on Saturday with Friday's date and an empty Saturday file. Both counts are zero, which would pass a naive equal-count check. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-06-27.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0513. [Scenario] Reconciliation

**Question.** For the weekend as-of incident on 2026-06-27, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Someone scheduled the official job on Saturday with Friday's date and an empty Saturday file. Both counts are zero, which would pass a naive equal-count check. The proof I require is: The calendar says 2026-06-27 is not a business day. Friday's official data already exists. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for weekend as-of: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0514. [Practical] Automation

**Question.** What permanent control do you add after the weekend as-of incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Official runs take a business-calendar date. An empty non-business file must not replace Friday. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-27 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled weekend as-of uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Someone scheduled the official job on Saturday with Friday's date and an empty Saturday file. Both counts are zero, which would pass a naive equal-count check.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0515. [Scenario] Production support

**Question.** Support calls you about weekend as-of on as-of 2026-06-27. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-27 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Someone scheduled the official job on Saturday with Friday's date and an empty Saturday file. Both counts are zero, which would pass a naive equal-count check.

**Real example.** In the ticket I would write the proof line: The calendar says 2026-06-27 is not a business day. Friday's official data already exists. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0516. [Practical] SQL

**Question.** For the weekend as-of case on 2026-06-27, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-27 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Someone scheduled the official job on Saturday with Friday's date and an empty Saturday file. Both counts are zero, which would pass a naive equal-count check.

**Real example.** A confirming result for weekend as-of matches this proof: The calendar says 2026-06-27 is not a business day. Friday's official data already exists.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0517. [Practical] pandas

**Question.** How do you implement the weekend as-of check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Someone scheduled the official job on Saturday with Friday's date and an empty Saturday file. Both counts are zero, which would pass a naive equal-count check.

**Real example.** On a tiny fixture for weekend as-of, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Official runs take a business-calendar date. An empty non-business file must not replace Friday.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0518. [Senior] Market risk and controls

**Question.** The desk asks whether the weekend as-of issue on 2026-06-27 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Someone scheduled the official job on Saturday with Friday's date and an empty Saturday file. Both counts are zero, which would pass a naive equal-count check.

**Real example.** Evidence I would put on the bridge call for weekend as-of: The calendar says 2026-06-27 is not a business day. Friday's official data already exists. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0519. [Scenario] Reconciliation

**Question.** On 2026-06-29 the duplicate column case has header count 5 and detail or target count 5. Header amount is 50.00 and the compared amount is 25.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 5 minus compared count 5). The amount difference is 25.00 (header 50.00 minus compared amount 25.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case duplicate column: The CSV has two columns named notional. pandas kept both and the job read the wrong one. I would put count difference 0 and amount difference 25.00 on the break summary for as-of 2026-06-29.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0520. [Scenario] Reconciliation

**Question.** For the duplicate column incident on 2026-06-29, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The CSV has two columns named notional. pandas kept both and the job read the wrong one. The proof I require is: Header is trade_id,notional,notional. The second notional is a partial amount. I tie that evidence to the count difference of 0 and the amount difference of 25.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for duplicate column: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0521. [Practical] Automation

**Question.** What permanent control do you add after the duplicate column incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Fail the schema check on duplicate column names. Do not silently use the first or the last. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-29 numbers at a small scale: count gap 0 and amount gap 25.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled duplicate column uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The CSV has two columns named notional. pandas kept both and the job read the wrong one.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0522. [Scenario] Production support

**Question.** Support calls you about duplicate column on as-of 2026-06-29. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-29 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 25.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The CSV has two columns named notional. pandas kept both and the job read the wrong one.

**Real example.** In the ticket I would write the proof line: Header is trade_id,notional,notional. The second notional is a partial amount. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0523. [Practical] SQL

**Question.** For the duplicate column case on 2026-06-29, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-29 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 25.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The CSV has two columns named notional. pandas kept both and the job read the wrong one.

**Real example.** A confirming result for duplicate column matches this proof: Header is trade_id,notional,notional. The second notional is a partial amount.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0524. [Practical] pandas

**Question.** How do you implement the duplicate column check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 25.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The CSV has two columns named notional. pandas kept both and the job read the wrong one.

**Real example.** On a tiny fixture for duplicate column, the expected evidence difference is count 0 and amount 25.00. Prevention to encode beside the test: Fail the schema check on duplicate column names. Do not silently use the first or the last.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0525. [Senior] Market risk and controls

**Question.** The desk asks whether the duplicate column issue on 2026-06-29 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 25.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The CSV has two columns named notional. pandas kept both and the job read the wrong one.

**Real example.** Evidence I would put on the bridge call for duplicate column: Header is trade_id,notional,notional. The second notional is a partial amount. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0526. [Scenario] Reconciliation

**Question.** On 2026-06-30 the boolean true true case has header count 8 and detail or target count 8. Header amount is 80.00 and the compared amount is 30.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 8 minus compared count 8). The amount difference is 50.00 (header 80.00 minus compared amount 30.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case boolean true true: A flag column contained the strings 'TRUE', 'True', and '1'. Only one of them was treated as true, so rows were excluded. I would put count difference 0 and amount difference 50.00 on the break summary for as-of 2026-06-30.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0527. [Scenario] Reconciliation

**Question.** For the boolean true true incident on 2026-06-30, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A flag column contained the strings 'TRUE', 'True', and '1'. Only one of them was treated as true, so rows were excluded. The proof I require is: Three rows marked true in the business sense were filtered out. Their notional is 50. I tie that evidence to the count difference of 0 and the amount difference of 50.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for boolean true true: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0528. [Practical] Automation

**Question.** What permanent control do you add after the boolean true true incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Map the contracted tokens explicitly. Anything else fails validation rather than becoming false. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-06-30 numbers at a small scale: count gap 0 and amount gap 50.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled boolean true true uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A flag column contained the strings 'TRUE', 'True', and '1'. Only one of them was treated as true, so rows were excluded.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0529. [Scenario] Production support

**Question.** Support calls you about boolean true true on as-of 2026-06-30. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-06-30 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 50.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A flag column contained the strings 'TRUE', 'True', and '1'. Only one of them was treated as true, so rows were excluded.

**Real example.** In the ticket I would write the proof line: Three rows marked true in the business sense were filtered out. Their notional is 50. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0530. [Practical] SQL

**Question.** For the boolean true true case on 2026-06-30, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-06-30 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 50.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A flag column contained the strings 'TRUE', 'True', and '1'. Only one of them was treated as true, so rows were excluded.

**Real example.** A confirming result for boolean true true matches this proof: Three rows marked true in the business sense were filtered out. Their notional is 50.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0531. [Practical] pandas

**Question.** How do you implement the boolean true true check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 50.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A flag column contained the strings 'TRUE', 'True', and '1'. Only one of them was treated as true, so rows were excluded.

**Real example.** On a tiny fixture for boolean true true, the expected evidence difference is count 0 and amount 50.00. Prevention to encode beside the test: Map the contracted tokens explicitly. Anything else fails validation rather than becoming false.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0532. [Senior] Market risk and controls

**Question.** The desk asks whether the boolean true true issue on 2026-06-30 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 50.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A flag column contained the strings 'TRUE', 'True', and '1'. Only one of them was treated as true, so rows were excluded.

**Real example.** Evidence I would put on the bridge call for boolean true true: Three rows marked true in the business sense were filtered out. Their notional is 50. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0533. [Scenario] Reconciliation

**Question.** On 2026-07-01 the join to calendar fanout case has header count 10 and detail or target count 10. Header amount is 100.00 and the compared amount is 100.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 10 minus compared count 10). The amount difference is 0.00 (header 100.00 minus compared amount 100.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case join to calendar fanout: A join to a calendar with two rows per date duplicated trades in an intermediate frame. A later distinct hid the duplication and dropped a real duplicate defect. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-01.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0534. [Scenario] Reconciliation

**Question.** For the join to calendar fanout incident on 2026-07-01, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A join to a calendar with two rows per date duplicated trades in an intermediate frame. A later distinct hid the duplication and dropped a real duplicate defect. The proof I require is: calendar has two sessions for 2026-07-01. The intermediate count doubles, then SELECT DISTINCT collapses it. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for join to calendar fanout: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0535. [Practical] Automation

**Question.** What permanent control do you add after the join to calendar fanout incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Join on a unique calendar key. Do not use DISTINCT as a data-quality fix. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-01 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled join to calendar fanout uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A join to a calendar with two rows per date duplicated trades in an intermediate frame. A later distinct hid the duplication and dropped a real duplicate defect.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0536. [Scenario] Production support

**Question.** Support calls you about join to calendar fanout on as-of 2026-07-01. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-01 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A join to a calendar with two rows per date duplicated trades in an intermediate frame. A later distinct hid the duplication and dropped a real duplicate defect.

**Real example.** In the ticket I would write the proof line: calendar has two sessions for 2026-07-01. The intermediate count doubles, then SELECT DISTINCT collapses it. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0537. [Practical] SQL

**Question.** For the join to calendar fanout case on 2026-07-01, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-01 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A join to a calendar with two rows per date duplicated trades in an intermediate frame. A later distinct hid the duplication and dropped a real duplicate defect.

**Real example.** A confirming result for join to calendar fanout matches this proof: calendar has two sessions for 2026-07-01. The intermediate count doubles, then SELECT DISTINCT collapses it.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0538. [Practical] pandas

**Question.** How do you implement the join to calendar fanout check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A join to a calendar with two rows per date duplicated trades in an intermediate frame. A later distinct hid the duplication and dropped a real duplicate defect.

**Real example.** On a tiny fixture for join to calendar fanout, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Join on a unique calendar key. Do not use DISTINCT as a data-quality fix.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0539. [Senior] Market risk and controls

**Question.** The desk asks whether the join to calendar fanout issue on 2026-07-01 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A join to a calendar with two rows per date duplicated trades in an intermediate frame. A later distinct hid the duplication and dropped a real duplicate defect.

**Real example.** Evidence I would put on the bridge call for join to calendar fanout: calendar has two sessions for 2026-07-01. The intermediate count doubles, then SELECT DISTINCT collapses it. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0540. [Scenario] Reconciliation

**Question.** On 2026-07-02 the rounded display case has header count 1 and detail or target count 1. Header amount is 0.01 and the compared amount is 0.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1 minus compared count 1). The amount difference is 0.01 (header 0.01 minus compared amount 0.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case rounded display: The UI shows 0.00 because it displays two digits after rounding a 0.004 value. The control compared the display extract. I would put count difference 0 and amount difference 0.01 on the break summary for as-of 2026-07-02.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0541. [Scenario] Reconciliation

**Question.** For the rounded display incident on 2026-07-02, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The UI shows 0.00 because it displays two digits after rounding a 0.004 value. The control compared the display extract. The proof I require is: Database value is 0.004. The report format is 0.00. The threshold is 0.01, so the stored value is inside tolerance but the display looks like zero. I tie that evidence to the count difference of 0 and the amount difference of 0.01. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for rounded display: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0542. [Practical] Automation

**Question.** What permanent control do you add after the rounded display incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reconcile stored values. Check formatting only as a presentation test. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-02 numbers at a small scale: count gap 0 and amount gap 0.01. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled rounded display uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The UI shows 0.00 because it displays two digits after rounding a 0.004 value. The control compared the display extract.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0543. [Scenario] Production support

**Question.** Support calls you about rounded display on as-of 2026-07-02. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-02 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.01 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The UI shows 0.00 because it displays two digits after rounding a 0.004 value. The control compared the display extract.

**Real example.** In the ticket I would write the proof line: Database value is 0.004. The report format is 0.00. The threshold is 0.01, so the stored value is inside tolerance but the display looks like zero. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0544. [Practical] SQL

**Question.** For the rounded display case on 2026-07-02, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-02 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.01. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The UI shows 0.00 because it displays two digits after rounding a 0.004 value. The control compared the display extract.

**Real example.** A confirming result for rounded display matches this proof: Database value is 0.004. The report format is 0.00. The threshold is 0.01, so the stored value is inside tolerance but the display looks like zero.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0545. [Practical] pandas

**Question.** How do you implement the rounded display check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.01. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The UI shows 0.00 because it displays two digits after rounding a 0.004 value. The control compared the display extract.

**Real example.** On a tiny fixture for rounded display, the expected evidence difference is count 0 and amount 0.01. Prevention to encode beside the test: Reconcile stored values. Check formatting only as a presentation test.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0546. [Senior] Market risk and controls

**Question.** The desk asks whether the rounded display issue on 2026-07-02 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.01 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The UI shows 0.00 because it displays two digits after rounding a 0.004 value. The control compared the display extract.

**Real example.** Evidence I would put on the bridge call for rounded display: Database value is 0.004. The report format is 0.00. The threshold is 0.01, so the stored value is inside tolerance but the display looks like zero. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0547. [Scenario] Reconciliation

**Question.** On 2026-07-03 the null join book case has header count 4 and detail or target count 3. Header amount is 40.00 and the compared amount is 30.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 4 minus compared count 3). The amount difference is 10.00 (header 40.00 minus compared amount 30.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case null join book: One trade has a null book_id. The book-level inner join removed it. The book report ties and the trade is gone. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-07-03.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0548. [Scenario] Reconciliation

**Question.** For the null join book incident on 2026-07-03, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: One trade has a null book_id. The book-level inner join removed it. The book report ties and the trade is gone. The proof I require is: Trade T-null has notional 10 and book_id NULL. Book sums match at 30. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for null join book: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0549. [Practical] Automation

**Question.** What permanent control do you add after the null join book incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Null keys fail their own rule and must remain visible in an outer compare. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-03 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled null join book uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: One trade has a null book_id. The book-level inner join removed it. The book report ties and the trade is gone.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0550. [Scenario] Production support

**Question.** Support calls you about null join book on as-of 2026-07-03. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-03 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: One trade has a null book_id. The book-level inner join removed it. The book report ties and the trade is gone.

**Real example.** In the ticket I would write the proof line: Trade T-null has notional 10 and book_id NULL. Book sums match at 30. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0551. [Practical] SQL

**Question.** For the null join book case on 2026-07-03, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-07-03 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: One trade has a null book_id. The book-level inner join removed it. The book report ties and the trade is gone.

**Real example.** A confirming result for null join book matches this proof: Trade T-null has notional 10 and book_id NULL. Book sums match at 30.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0552. [Practical] pandas

**Question.** How do you implement the null join book check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: One trade has a null book_id. The book-level inner join removed it. The book report ties and the trade is gone.

**Real example.** On a tiny fixture for null join book, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: Null keys fail their own rule and must remain visible in an outer compare.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0553. [Senior] Market risk and controls

**Question.** The desk asks whether the null join book issue on 2026-07-03 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: One trade has a null book_id. The book-level inner join removed it. The book report ties and the trade is gone.

**Real example.** Evidence I would put on the bridge call for null join book: Trade T-null has notional 10 and book_id NULL. Book sums match at 30. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0554. [Scenario] Reconciliation

**Question.** On 2026-07-06 the incremental delete missed case has header count 20 and detail or target count 21. Header amount is 200.00 and the compared amount is 210.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -1 (header 20 minus compared count 21). The amount difference is -10.00 (header 200.00 minus compared amount 210.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case incremental delete missed: A source delete was not captured. The extra target row is a trade cancelled today that CDC never sent as a delete. I would put count difference -1 and amount difference -10.00 on the break summary for as-of 2026-07-06.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0555. [Scenario] Reconciliation

**Question.** For the incremental delete missed incident on 2026-07-06, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A source delete was not captured. The extra target row is a trade cancelled today that CDC never sent as a delete. The proof I require is: Source no longer has T-9. Target still has T-9 from yesterday's snapshot. The CDC file has no D record. I tie that evidence to the count difference of -1 and the amount difference of -10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for incremental delete missed: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0556. [Practical] Automation

**Question.** What permanent control do you add after the incremental delete missed incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Test insert, update, and delete. A snapshot reconcile catches a missed delete that a pure insert feed will not. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-06 numbers at a small scale: count gap -1 and amount gap -10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled incremental delete missed uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A source delete was not captured. The extra target row is a trade cancelled today that CDC never sent as a delete.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0557. [Scenario] Production support

**Question.** Support calls you about incremental delete missed on as-of 2026-07-06. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-06 and not a shifted server date. I reproduce the count gap of -1 and the amount gap of -10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A source delete was not captured. The extra target row is a trade cancelled today that CDC never sent as a delete.

**Real example.** In the ticket I would write the proof line: Source no longer has T-9. Target still has T-9 from yesterday's snapshot. The CDC file has no D record. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0558. [Practical] SQL

**Question.** For the incremental delete missed case on 2026-07-06, what is the first SQL you run, and what result would confirm the count gap of -1?

**Answer.** I filter both sides to as_of_date 2026-07-06 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -1 and the amount gap is -10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A source delete was not captured. The extra target row is a trade cancelled today that CDC never sent as a delete.

**Real example.** A confirming result for incremental delete missed matches this proof: Source no longer has T-9. Target still has T-9 from yesterday's snapshot. The CDC file has no D record.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0559. [Practical] pandas

**Question.** How do you implement the incremental delete missed check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -1 and amount difference -10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A source delete was not captured. The extra target row is a trade cancelled today that CDC never sent as a delete.

**Real example.** On a tiny fixture for incremental delete missed, the expected evidence difference is count -1 and amount -10.00. Prevention to encode beside the test: Test insert, update, and delete. A snapshot reconcile catches a missed delete that a pure insert feed will not.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0560. [Senior] Market risk and controls

**Question.** The desk asks whether the incremental delete missed issue on 2026-07-06 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -1 or the amount gap of -10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A source delete was not captured. The extra target row is a trade cancelled today that CDC never sent as a delete.

**Real example.** Evidence I would put on the bridge call for incremental delete missed: Source no longer has T-9. Target still has T-9 from yesterday's snapshot. The CDC file has no D record. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0561. [Scenario] Reconciliation

**Question.** On 2026-07-07 the partition swap early case has header count 100 and detail or target count 40. Header amount is 1000.00 and the compared amount is 400.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 60 (header 100 minus compared count 40). The amount difference is 600.00 (header 1000.00 minus compared amount 400.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case partition swap early: The new partition was swapped in before the control finished. Consumers read a partial partition. I would put count difference 60 and amount difference 600.00 on the break summary for as-of 2026-07-07.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0562. [Scenario] Reconciliation

**Question.** For the partition swap early incident on 2026-07-07, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The new partition was swapped in before the control finished. Consumers read a partial partition. The proof I require is: The audit shows the swap at 01:10 and the control failure at 01:12. Row count at 01:11 was 40. I tie that evidence to the count difference of 60 and the amount difference of 600.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for partition swap early: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0563. [Practical] Automation

**Question.** What permanent control do you add after the partition swap early incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Swap only after fail-severity rules pass. Until then, consumers keep the previous partition. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-07 numbers at a small scale: count gap 60 and amount gap 600.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled partition swap early uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The new partition was swapped in before the control finished. Consumers read a partial partition.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0564. [Scenario] Production support

**Question.** Support calls you about partition swap early on as-of 2026-07-07. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-07 and not a shifted server date. I reproduce the count gap of 60 and the amount gap of 600.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The new partition was swapped in before the control finished. Consumers read a partial partition.

**Real example.** In the ticket I would write the proof line: The audit shows the swap at 01:10 and the control failure at 01:12. Row count at 01:11 was 40. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0565. [Practical] SQL

**Question.** For the partition swap early case on 2026-07-07, what is the first SQL you run, and what result would confirm the count gap of 60?

**Answer.** I filter both sides to as_of_date 2026-07-07 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 60 and the amount gap is 600.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The new partition was swapped in before the control finished. Consumers read a partial partition.

**Real example.** A confirming result for partition swap early matches this proof: The audit shows the swap at 01:10 and the control failure at 01:12. Row count at 01:11 was 40.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0566. [Practical] pandas

**Question.** How do you implement the partition swap early check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 60 and amount difference 600.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The new partition was swapped in before the control finished. Consumers read a partial partition.

**Real example.** On a tiny fixture for partition swap early, the expected evidence difference is count 60 and amount 600.00. Prevention to encode beside the test: Swap only after fail-severity rules pass. Until then, consumers keep the previous partition.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0567. [Senior] Market risk and controls

**Question.** The desk asks whether the partition swap early issue on 2026-07-07 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 60 or the amount gap of 600.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The new partition was swapped in before the control finished. Consumers read a partial partition.

**Real example.** Evidence I would put on the bridge call for partition swap early: The audit shows the swap at 01:10 and the control failure at 01:12. Row count at 01:11 was 40. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0568. [Scenario] Reconciliation

**Question.** On 2026-07-08 the quote in field case has header count 6 and detail or target count 5. Header amount is 60.00 and the compared amount is 50.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 6 minus compared count 5). The amount difference is 10.00 (header 60.00 minus compared amount 50.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case quote in field: A book name contains a comma inside quotes. A naive split shifted the columns and one row was rejected. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-07-08.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0569. [Scenario] Reconciliation

**Question.** For the quote in field incident on 2026-07-08, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A book name contains a comma inside quotes. A naive split shifted the columns and one row was rejected. The proof I require is: The raw line is T-1,"BOOK, A",10. A split on comma produces four fields. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for quote in field: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0570. [Practical] Automation

**Question.** What permanent control do you add after the quote in field incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Use the csv module or a real parser. Test an embedded comma and an embedded quote. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-08 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled quote in field uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A book name contains a comma inside quotes. A naive split shifted the columns and one row was rejected.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0571. [Scenario] Production support

**Question.** Support calls you about quote in field on as-of 2026-07-08. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-08 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A book name contains a comma inside quotes. A naive split shifted the columns and one row was rejected.

**Real example.** In the ticket I would write the proof line: The raw line is T-1,"BOOK, A",10. A split on comma produces four fields. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0572. [Practical] SQL

**Question.** For the quote in field case on 2026-07-08, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-07-08 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A book name contains a comma inside quotes. A naive split shifted the columns and one row was rejected.

**Real example.** A confirming result for quote in field matches this proof: The raw line is T-1,"BOOK, A",10. A split on comma produces four fields.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0573. [Practical] pandas

**Question.** How do you implement the quote in field check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A book name contains a comma inside quotes. A naive split shifted the columns and one row was rejected.

**Real example.** On a tiny fixture for quote in field, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: Use the csv module or a real parser. Test an embedded comma and an embedded quote.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0574. [Senior] Market risk and controls

**Question.** The desk asks whether the quote in field issue on 2026-07-08 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A book name contains a comma inside quotes. A naive split shifted the columns and one row was rejected.

**Real example.** Evidence I would put on the bridge call for quote in field: The raw line is T-1,"BOOK, A",10. A split on comma produces four fields. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0575. [Scenario] Reconciliation

**Question.** On 2026-07-09 the multiline field case has header count 4 and detail or target count 3. Header amount is 40.00 and the compared amount is 30.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 4 minus compared count 3). The amount difference is 10.00 (header 40.00 minus compared amount 30.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case multiline field: A quoted field contains a newline. A line-count control said the file was short one record. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-07-09.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0576. [Scenario] Reconciliation

**Question.** For the multiline field incident on 2026-07-09, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A quoted field contains a newline. A line-count control said the file was short one record. The proof I require is: csv.reader returns 4 records. A raw line count returns 5 because one field has a newline. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for multiline field: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0577. [Practical] Automation

**Question.** What permanent control do you add after the multiline field incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Count parsed records, not physical lines, when the format allows quoted newlines. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-09 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled multiline field uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A quoted field contains a newline. A line-count control said the file was short one record.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0578. [Scenario] Production support

**Question.** Support calls you about multiline field on as-of 2026-07-09. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-09 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A quoted field contains a newline. A line-count control said the file was short one record.

**Real example.** In the ticket I would write the proof line: csv.reader returns 4 records. A raw line count returns 5 because one field has a newline. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0579. [Practical] SQL

**Question.** For the multiline field case on 2026-07-09, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-07-09 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A quoted field contains a newline. A line-count control said the file was short one record.

**Real example.** A confirming result for multiline field matches this proof: csv.reader returns 4 records. A raw line count returns 5 because one field has a newline.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0580. [Practical] pandas

**Question.** How do you implement the multiline field check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A quoted field contains a newline. A line-count control said the file was short one record.

**Real example.** On a tiny fixture for multiline field, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: Count parsed records, not physical lines, when the format allows quoted newlines.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0581. [Senior] Market risk and controls

**Question.** The desk asks whether the multiline field issue on 2026-07-09 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A quoted field contains a newline. A line-count control said the file was short one record.

**Real example.** Evidence I would put on the bridge call for multiline field: csv.reader returns 4 records. A raw line count returns 5 because one field has a newline. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0582. [Scenario] Reconciliation

**Question.** On 2026-07-10 the daylight saving case has header count 2 and detail or target count 2. Header amount is 20.00 and the compared amount is 20.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is 0.00 (header 20.00 minus compared amount 20.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case daylight saving: A timestamp near the DST change was converted twice and the business date flipped in one region. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-10.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0583. [Scenario] Reconciliation

**Question.** For the daylight saving incident on 2026-07-10, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A timestamp near the DST change was converted twice and the business date flipped in one region. The proof I require is: The event time is 2026-11-01 01:30 America/New_York. A second conversion moved it to the prior date. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for daylight saving: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0584. [Practical] Automation

**Question.** What permanent control do you add after the daylight saving incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Store the business date as a date supplied by the source. Convert time zones once, with an explicit zone. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-10 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled daylight saving uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A timestamp near the DST change was converted twice and the business date flipped in one region.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0585. [Scenario] Production support

**Question.** Support calls you about daylight saving on as-of 2026-07-10. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-10 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A timestamp near the DST change was converted twice and the business date flipped in one region.

**Real example.** In the ticket I would write the proof line: The event time is 2026-11-01 01:30 America/New_York. A second conversion moved it to the prior date. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0586. [Practical] SQL

**Question.** For the daylight saving case on 2026-07-10, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-10 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A timestamp near the DST change was converted twice and the business date flipped in one region.

**Real example.** A confirming result for daylight saving matches this proof: The event time is 2026-11-01 01:30 America/New_York. A second conversion moved it to the prior date.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0587. [Practical] pandas

**Question.** How do you implement the daylight saving check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A timestamp near the DST change was converted twice and the business date flipped in one region.

**Real example.** On a tiny fixture for daylight saving, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Store the business date as a date supplied by the source. Convert time zones once, with an explicit zone.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0588. [Senior] Market risk and controls

**Question.** The desk asks whether the daylight saving issue on 2026-07-10 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A timestamp near the DST change was converted twice and the business date flipped in one region.

**Real example.** Evidence I would put on the bridge call for daylight saving: The event time is 2026-11-01 01:30 America/New_York. A second conversion moved it to the prior date. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0589. [Scenario] Reconciliation

**Question.** On 2026-07-13 the ratio not money case has header count 2 and detail or target count 2. Header amount is 100.00 and the compared amount is 100.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is 0.00 (header 100.00 minus compared amount 100.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case ratio not money: A price return was compared with Decimal money logic and flagged because a float ratio differed at the 12th digit. The notionals tied. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-13.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0590. [Scenario] Reconciliation

**Question.** For the ratio not money incident on 2026-07-13, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A price return was compared with Decimal money logic and flagged because a float ratio differed at the 12th digit. The notionals tied. The proof I require is: Notional matches. The return 0.1 and 0.3 was a float ratio used only for a dashboard. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for ratio not money: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0591. [Practical] Automation

**Question.** What permanent control do you add after the ratio not money incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Use Decimal for tied amounts. Allow a documented float epsilon only for non-financial ratios, and do not mix them in one assert. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-13 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled ratio not money uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A price return was compared with Decimal money logic and flagged because a float ratio differed at the 12th digit. The notionals tied.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0592. [Scenario] Production support

**Question.** Support calls you about ratio not money on as-of 2026-07-13. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-13 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A price return was compared with Decimal money logic and flagged because a float ratio differed at the 12th digit. The notionals tied.

**Real example.** In the ticket I would write the proof line: Notional matches. The return 0.1 and 0.3 was a float ratio used only for a dashboard. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0593. [Practical] SQL

**Question.** For the ratio not money case on 2026-07-13, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-13 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A price return was compared with Decimal money logic and flagged because a float ratio differed at the 12th digit. The notionals tied.

**Real example.** A confirming result for ratio not money matches this proof: Notional matches. The return 0.1 and 0.3 was a float ratio used only for a dashboard.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0594. [Practical] pandas

**Question.** How do you implement the ratio not money check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A price return was compared with Decimal money logic and flagged because a float ratio differed at the 12th digit. The notionals tied.

**Real example.** On a tiny fixture for ratio not money, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Use Decimal for tied amounts. Allow a documented float epsilon only for non-financial ratios, and do not mix them in one assert.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0595. [Senior] Market risk and controls

**Question.** The desk asks whether the ratio not money issue on 2026-07-13 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A price return was compared with Decimal money logic and flagged because a float ratio differed at the 12th digit. The notionals tied.

**Real example.** Evidence I would put on the bridge call for ratio not money: Notional matches. The return 0.1 and 0.3 was a float ratio used only for a dashboard. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0596. [Scenario] Reconciliation

**Question.** On 2026-07-14 the ownerless break case has header count 9 and detail or target count 8. Header amount is 90.00 and the compared amount is 80.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 9 minus compared count 8). The amount difference is 10.00 (header 90.00 minus compared amount 80.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case ownerless break: The check found a missing trade and wrote it to a file nobody reads. The official report still published. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-07-14.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0597. [Scenario] Reconciliation

**Question.** For the ownerless break incident on 2026-07-14, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The check found a missing trade and wrote it to a file nobody reads. The official report still published. The proof I require is: dq_break has the row. The job exit code was 0 because the writer forgot to set failed=True. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for ownerless break: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0598. [Practical] Automation

**Question.** What permanent control do you add after the ownerless break incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Evidence without a failing status does not control the batch. Test that one missing key produces exit code 1. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-14 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled ownerless break uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The check found a missing trade and wrote it to a file nobody reads. The official report still published.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0599. [Scenario] Production support

**Question.** Support calls you about ownerless break on as-of 2026-07-14. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-14 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The check found a missing trade and wrote it to a file nobody reads. The official report still published.

**Real example.** In the ticket I would write the proof line: dq_break has the row. The job exit code was 0 because the writer forgot to set failed=True. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0600. [Practical] SQL

**Question.** For the ownerless break case on 2026-07-14, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-07-14 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The check found a missing trade and wrote it to a file nobody reads. The official report still published.

**Real example.** A confirming result for ownerless break matches this proof: dq_break has the row. The job exit code was 0 because the writer forgot to set failed=True.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0601. [Practical] pandas

**Question.** How do you implement the ownerless break check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The check found a missing trade and wrote it to a file nobody reads. The official report still published.

**Real example.** On a tiny fixture for ownerless break, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: Evidence without a failing status does not control the batch. Test that one missing key produces exit code 1.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0602. [Senior] Market risk and controls

**Question.** The desk asks whether the ownerless break issue on 2026-07-14 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The check found a missing trade and wrote it to a file nobody reads. The official report still published.

**Real example.** Evidence I would put on the bridge call for ownerless break: dq_break has the row. The job exit code was 0 because the writer forgot to set failed=True. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0603. [Scenario] Reconciliation

**Question.** On 2026-07-15 the reused run id case has header count 9 and detail or target count 9. Header amount is 90.00 and the compared amount is 90.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 9 minus compared count 9). The amount difference is 0.00 (header 90.00 minus compared amount 90.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case reused run id: Two hosts generated the same run_id from the date only. Their logs interleaved and the investigation attached the wrong file to the run. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-15.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0604. [Scenario] Reconciliation

**Question.** For the reused run id incident on 2026-07-15, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Two hosts generated the same run_id from the date only. Their logs interleaved and the investigation attached the wrong file to the run. The proof I require is: run_id is 20260715 on both hosts. Host B processed a different book set. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for reused run id: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0605. [Practical] Automation

**Question.** What permanent control do you add after the reused run id incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Generate a unique run_id, preferably a UUID, and include the host. Do not use the date as an identifier. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-15 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled reused run id uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Two hosts generated the same run_id from the date only. Their logs interleaved and the investigation attached the wrong file to the run.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0606. [Scenario] Production support

**Question.** Support calls you about reused run id on as-of 2026-07-15. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-15 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Two hosts generated the same run_id from the date only. Their logs interleaved and the investigation attached the wrong file to the run.

**Real example.** In the ticket I would write the proof line: run_id is 20260715 on both hosts. Host B processed a different book set. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0607. [Practical] SQL

**Question.** For the reused run id case on 2026-07-15, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-15 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Two hosts generated the same run_id from the date only. Their logs interleaved and the investigation attached the wrong file to the run.

**Real example.** A confirming result for reused run id matches this proof: run_id is 20260715 on both hosts. Host B processed a different book set.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0608. [Practical] pandas

**Question.** How do you implement the reused run id check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Two hosts generated the same run_id from the date only. Their logs interleaved and the investigation attached the wrong file to the run.

**Real example.** On a tiny fixture for reused run id, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Generate a unique run_id, preferably a UUID, and include the host. Do not use the date as an identifier.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0609. [Senior] Market risk and controls

**Question.** The desk asks whether the reused run id issue on 2026-07-15 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Two hosts generated the same run_id from the date only. Their logs interleaved and the investigation attached the wrong file to the run.

**Real example.** Evidence I would put on the bridge call for reused run id: run_id is 20260715 on both hosts. Host B processed a different book set. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0610. [Scenario] Reconciliation

**Question.** On 2026-07-16 the approved adjustment case has header count 5 and detail or target count 4. Header amount is 50.00 and the compared amount is 40.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 5 minus compared count 4). The amount difference is 10.00 (header 50.00 minus compared amount 40.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case approved adjustment: A 10.00 difference is covered by an approved adjustment entry. The check failed because it did not read the adjustment register. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-07-16.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0611. [Scenario] Reconciliation

**Question.** For the approved adjustment incident on 2026-07-16, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A 10.00 difference is covered by an approved adjustment entry. The check failed because it did not read the adjustment register. The proof I require is: adjustment table has trade_id T-2 amount 10.00 with approver and ticket id. Source minus target equals 10.00. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for approved adjustment: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0612. [Practical] Automation

**Question.** What permanent control do you add after the approved adjustment incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Load approved adjustments into the tie-out. Cite the ticket on the evidence. Anything without a ticket stays open. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-16 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled approved adjustment uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A 10.00 difference is covered by an approved adjustment entry. The check failed because it did not read the adjustment register.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0613. [Scenario] Production support

**Question.** Support calls you about approved adjustment on as-of 2026-07-16. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-16 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A 10.00 difference is covered by an approved adjustment entry. The check failed because it did not read the adjustment register.

**Real example.** In the ticket I would write the proof line: adjustment table has trade_id T-2 amount 10.00 with approver and ticket id. Source minus target equals 10.00. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0614. [Practical] SQL

**Question.** For the approved adjustment case on 2026-07-16, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-07-16 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A 10.00 difference is covered by an approved adjustment entry. The check failed because it did not read the adjustment register.

**Real example.** A confirming result for approved adjustment matches this proof: adjustment table has trade_id T-2 amount 10.00 with approver and ticket id. Source minus target equals 10.00.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0615. [Practical] pandas

**Question.** How do you implement the approved adjustment check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A 10.00 difference is covered by an approved adjustment entry. The check failed because it did not read the adjustment register.

**Real example.** On a tiny fixture for approved adjustment, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: Load approved adjustments into the tie-out. Cite the ticket on the evidence. Anything without a ticket stays open.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0616. [Senior] Market risk and controls

**Question.** The desk asks whether the approved adjustment issue on 2026-07-16 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A 10.00 difference is covered by an approved adjustment entry. The check failed because it did not read the adjustment register.

**Real example.** Evidence I would put on the bridge call for approved adjustment: adjustment table has trade_id T-2 amount 10.00 with approver and ticket id. Source minus target equals 10.00. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0617. [Scenario] Reconciliation

**Question.** On 2026-07-17 the over adjustment case has header count 5 and detail or target count 4. Header amount is 50.00 and the compared amount is 40.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 5 minus compared count 4). The amount difference is 10.00 (header 50.00 minus compared amount 40.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case over adjustment: An adjustment of 100.00 was applied to a 10.00 break, hiding a 90.00 problem in the other direction. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-07-17.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0618. [Scenario] Reconciliation

**Question.** For the over adjustment incident on 2026-07-17, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: An adjustment of 100.00 was applied to a 10.00 break, hiding a 90.00 problem in the other direction. The proof I require is: The open difference after applying the ticket is -90.00. The job marked the rule passed. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for over adjustment: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0619. [Practical] Automation

**Question.** What permanent control do you add after the over adjustment incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Apply the adjustment and then test the remainder. A non-zero remainder stays open. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-17 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled over adjustment uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: An adjustment of 100.00 was applied to a 10.00 break, hiding a 90.00 problem in the other direction.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0620. [Scenario] Production support

**Question.** Support calls you about over adjustment on as-of 2026-07-17. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-17 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: An adjustment of 100.00 was applied to a 10.00 break, hiding a 90.00 problem in the other direction.

**Real example.** In the ticket I would write the proof line: The open difference after applying the ticket is -90.00. The job marked the rule passed. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0621. [Practical] SQL

**Question.** For the over adjustment case on 2026-07-17, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-07-17 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: An adjustment of 100.00 was applied to a 10.00 break, hiding a 90.00 problem in the other direction.

**Real example.** A confirming result for over adjustment matches this proof: The open difference after applying the ticket is -90.00. The job marked the rule passed.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0622. [Practical] pandas

**Question.** How do you implement the over adjustment check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: An adjustment of 100.00 was applied to a 10.00 break, hiding a 90.00 problem in the other direction.

**Real example.** On a tiny fixture for over adjustment, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: Apply the adjustment and then test the remainder. A non-zero remainder stays open.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0623. [Senior] Market risk and controls

**Question.** The desk asks whether the over adjustment issue on 2026-07-17 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: An adjustment of 100.00 was applied to a 10.00 break, hiding a 90.00 problem in the other direction.

**Real example.** Evidence I would put on the bridge call for over adjustment: The open difference after applying the ticket is -90.00. The job marked the rule passed. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0624. [Scenario] Reconciliation

**Question.** On 2026-07-20 the snapshot versus delta case has header count 100 and detail or target count 3. Header amount is 1000.00 and the compared amount is 30.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 97 (header 100 minus compared count 3). The amount difference is 970.00 (header 1000.00 minus compared amount 30.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case snapshot versus delta: The target feed is a delta of changed trades. The check compared it to a full snapshot and reported 97 false misses. I would put count difference 97 and amount difference 970.00 on the break summary for as-of 2026-07-20.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0625. [Scenario] Reconciliation

**Question.** For the snapshot versus delta incident on 2026-07-20, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The target feed is a delta of changed trades. The check compared it to a full snapshot and reported 97 false misses. The proof I require is: The file name contains DELTA. It has 3 keys. The snapshot table has 100 keys, and those 3 match on amount. I tie that evidence to the count difference of 97 and the amount difference of 970.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for snapshot versus delta: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0626. [Practical] Automation

**Question.** What permanent control do you add after the snapshot versus delta incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Confirm snapshot versus delta in the contract. For a delta, reconcile changed keys and also run a separate full snapshot check on the published table. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-20 numbers at a small scale: count gap 97 and amount gap 970.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled snapshot versus delta uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The target feed is a delta of changed trades. The check compared it to a full snapshot and reported 97 false misses.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0627. [Scenario] Production support

**Question.** Support calls you about snapshot versus delta on as-of 2026-07-20. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-20 and not a shifted server date. I reproduce the count gap of 97 and the amount gap of 970.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The target feed is a delta of changed trades. The check compared it to a full snapshot and reported 97 false misses.

**Real example.** In the ticket I would write the proof line: The file name contains DELTA. It has 3 keys. The snapshot table has 100 keys, and those 3 match on amount. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0628. [Practical] SQL

**Question.** For the snapshot versus delta case on 2026-07-20, what is the first SQL you run, and what result would confirm the count gap of 97?

**Answer.** I filter both sides to as_of_date 2026-07-20 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 97 and the amount gap is 970.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The target feed is a delta of changed trades. The check compared it to a full snapshot and reported 97 false misses.

**Real example.** A confirming result for snapshot versus delta matches this proof: The file name contains DELTA. It has 3 keys. The snapshot table has 100 keys, and those 3 match on amount.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0629. [Practical] pandas

**Question.** How do you implement the snapshot versus delta check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 97 and amount difference 970.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The target feed is a delta of changed trades. The check compared it to a full snapshot and reported 97 false misses.

**Real example.** On a tiny fixture for snapshot versus delta, the expected evidence difference is count 97 and amount 970.00. Prevention to encode beside the test: Confirm snapshot versus delta in the contract. For a delta, reconcile changed keys and also run a separate full snapshot check on the published table.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0630. [Senior] Market risk and controls

**Question.** The desk asks whether the snapshot versus delta issue on 2026-07-20 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 97 or the amount gap of 970.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The target feed is a delta of changed trades. The check compared it to a full snapshot and reported 97 false misses.

**Real example.** Evidence I would put on the bridge call for snapshot versus delta: The file name contains DELTA. It has 3 keys. The snapshot table has 100 keys, and those 3 match on amount. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0631. [Scenario] Reconciliation

**Question.** On 2026-07-21 the goodwill coerce case has header count 7 and detail or target count 7. Header amount is 70.00 and the compared amount is 70.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 7 minus compared count 7). The amount difference is 0.00 (header 70.00 minus compared amount 70.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case goodwill coerce: Invalid currency codes were replaced with USD so the domain check would pass. Amounts tied and the exposure was in the wrong currency bucket. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-21.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0632. [Scenario] Reconciliation

**Question.** For the goodwill coerce incident on 2026-07-21, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Invalid currency codes were replaced with USD so the domain check would pass. Amounts tied and the exposure was in the wrong currency bucket. The proof I require is: Raw currency is 'US'. The loader stored USD. Three rows are affected. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for goodwill coerce: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0633. [Practical] Automation

**Question.** What permanent control do you add after the goodwill coerce incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Do not coerce invalid domains to a default. Reject the row or fail the file. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-21 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled goodwill coerce uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Invalid currency codes were replaced with USD so the domain check would pass. Amounts tied and the exposure was in the wrong currency bucket.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0634. [Scenario] Production support

**Question.** Support calls you about goodwill coerce on as-of 2026-07-21. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-21 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Invalid currency codes were replaced with USD so the domain check would pass. Amounts tied and the exposure was in the wrong currency bucket.

**Real example.** In the ticket I would write the proof line: Raw currency is 'US'. The loader stored USD. Three rows are affected. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0635. [Practical] SQL

**Question.** For the goodwill coerce case on 2026-07-21, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-21 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Invalid currency codes were replaced with USD so the domain check would pass. Amounts tied and the exposure was in the wrong currency bucket.

**Real example.** A confirming result for goodwill coerce matches this proof: Raw currency is 'US'. The loader stored USD. Three rows are affected.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0636. [Practical] pandas

**Question.** How do you implement the goodwill coerce check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Invalid currency codes were replaced with USD so the domain check would pass. Amounts tied and the exposure was in the wrong currency bucket.

**Real example.** On a tiny fixture for goodwill coerce, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Do not coerce invalid domains to a default. Reject the row or fail the file.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0637. [Senior] Market risk and controls

**Question.** The desk asks whether the goodwill coerce issue on 2026-07-21 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Invalid currency codes were replaced with USD so the domain check would pass. Amounts tied and the exposure was in the wrong currency bucket.

**Real example.** Evidence I would put on the bridge call for goodwill coerce: Raw currency is 'US'. The loader stored USD. Three rows are affected. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0638. [Scenario] Reconciliation

**Question.** On 2026-07-22 the test order dependence case has header count 1 and detail or target count 1. Header amount is 1.00 and the compared amount is 1.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1 minus compared count 1). The amount difference is 0.00 (header 1.00 minus compared amount 1.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case test order dependence: A pytest depended on leftover rows from another test. It passed in the full suite and failed alone. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-22.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0639. [Scenario] Reconciliation

**Question.** For the test order dependence incident on 2026-07-22, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A pytest depended on leftover rows from another test. It passed in the full suite and failed alone. The proof I require is: Running the module alone finds an empty table. Running the suite finds rows inserted by test_load. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for test order dependence: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0640. [Practical] Automation

**Question.** What permanent control do you add after the test order dependence incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Each test builds its own fixture and cleans up. Do not depend on order. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-22 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled test order dependence uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A pytest depended on leftover rows from another test. It passed in the full suite and failed alone.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0641. [Scenario] Production support

**Question.** Support calls you about test order dependence on as-of 2026-07-22. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-22 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A pytest depended on leftover rows from another test. It passed in the full suite and failed alone.

**Real example.** In the ticket I would write the proof line: Running the module alone finds an empty table. Running the suite finds rows inserted by test_load. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0642. [Practical] SQL

**Question.** For the test order dependence case on 2026-07-22, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-22 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A pytest depended on leftover rows from another test. It passed in the full suite and failed alone.

**Real example.** A confirming result for test order dependence matches this proof: Running the module alone finds an empty table. Running the suite finds rows inserted by test_load.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0643. [Practical] pandas

**Question.** How do you implement the test order dependence check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A pytest depended on leftover rows from another test. It passed in the full suite and failed alone.

**Real example.** On a tiny fixture for test order dependence, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Each test builds its own fixture and cleans up. Do not depend on order.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0644. [Senior] Market risk and controls

**Question.** The desk asks whether the test order dependence issue on 2026-07-22 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A pytest depended on leftover rows from another test. It passed in the full suite and failed alone.

**Real example.** Evidence I would put on the bridge call for test order dependence: Running the module alone finds an empty table. Running the suite finds rows inserted by test_load. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0645. [Scenario] Reconciliation

**Question.** On 2026-07-23 the float key case has header count 3 and detail or target count 3. Header amount is 3.00 and the compared amount is 3.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 3 minus compared count 3). The amount difference is 0.00 (header 3.00 minus compared amount 3.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case float key: A key was a float book code 1.10. Binary float made 1.10 and 1.1 look different after a round trip. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-23.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0646. [Scenario] Reconciliation

**Question.** For the float key incident on 2026-07-23, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A key was a float book code 1.10. Binary float made 1.10 and 1.1 look different after a round trip. The proof I require is: One side has 1.1000000000000001. The business key is the string '1.10'. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for float key: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0647. [Practical] Automation

**Question.** What permanent control do you add after the float key incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Keys are strings or integers, not floats. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-23 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled float key uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A key was a float book code 1.10. Binary float made 1.10 and 1.1 look different after a round trip.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0648. [Scenario] Production support

**Question.** Support calls you about float key on as-of 2026-07-23. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-23 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A key was a float book code 1.10. Binary float made 1.10 and 1.1 look different after a round trip.

**Real example.** In the ticket I would write the proof line: One side has 1.1000000000000001. The business key is the string '1.10'. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0649. [Practical] SQL

**Question.** For the float key case on 2026-07-23, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-23 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A key was a float book code 1.10. Binary float made 1.10 and 1.1 look different after a round trip.

**Real example.** A confirming result for float key matches this proof: One side has 1.1000000000000001. The business key is the string '1.10'.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0650. [Practical] pandas

**Question.** How do you implement the float key check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A key was a float book code 1.10. Binary float made 1.10 and 1.1 look different after a round trip.

**Real example.** On a tiny fixture for float key, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Keys are strings or integers, not floats.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0651. [Senior] Market risk and controls

**Question.** The desk asks whether the float key issue on 2026-07-23 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A key was a float book code 1.10. Binary float made 1.10 and 1.1 look different after a round trip.

**Real example.** Evidence I would put on the bridge call for float key: One side has 1.1000000000000001. The business key is the string '1.10'. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0652. [Scenario] Reconciliation

**Question.** On 2026-07-24 the partial header total case has header count 10 and detail or target count 10. Header amount is 100.00 and the compared amount is 100.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 10 minus compared count 10). The amount difference is 0.00 (header 100.00 minus compared amount 100.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case partial header total: The header total includes only USD, while the detail includes USD and CAD. A single-currency compare failed even though each currency tied. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-24.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0653. [Scenario] Reconciliation

**Question.** For the partial header total incident on 2026-07-24, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The header total includes only USD, while the detail includes USD and CAD. A single-currency compare failed even though each currency tied. The proof I require is: Header says currency=USD amount=80. Detail USD is 80 and CAD is 20. The job compared 80 to 100. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for partial header total: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0654. [Practical] Automation

**Question.** What permanent control do you add after the partial header total incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Read the header definition. Compare like for like, by currency. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-24 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled partial header total uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The header total includes only USD, while the detail includes USD and CAD. A single-currency compare failed even though each currency tied.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0655. [Scenario] Production support

**Question.** Support calls you about partial header total on as-of 2026-07-24. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-24 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The header total includes only USD, while the detail includes USD and CAD. A single-currency compare failed even though each currency tied.

**Real example.** In the ticket I would write the proof line: Header says currency=USD amount=80. Detail USD is 80 and CAD is 20. The job compared 80 to 100. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0656. [Practical] SQL

**Question.** For the partial header total case on 2026-07-24, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-24 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The header total includes only USD, while the detail includes USD and CAD. A single-currency compare failed even though each currency tied.

**Real example.** A confirming result for partial header total matches this proof: Header says currency=USD amount=80. Detail USD is 80 and CAD is 20. The job compared 80 to 100.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0657. [Practical] pandas

**Question.** How do you implement the partial header total check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The header total includes only USD, while the detail includes USD and CAD. A single-currency compare failed even though each currency tied.

**Real example.** On a tiny fixture for partial header total, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Read the header definition. Compare like for like, by currency.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0658. [Senior] Market risk and controls

**Question.** The desk asks whether the partial header total issue on 2026-07-24 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The header total includes only USD, while the detail includes USD and CAD. A single-currency compare failed even though each currency tied.

**Real example.** Evidence I would put on the bridge call for partial header total: Header says currency=USD amount=80. Detail USD is 80 and CAD is 20. The job compared 80 to 100. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0659. [Scenario] Reconciliation

**Question.** On 2026-07-27 the manual rerun window case has header count 10 and detail or target count 10. Header amount is 100.00 and the compared amount is 140.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 10 minus compared count 10). The amount difference is -40.00 (header 100.00 minus compared amount 140.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case manual rerun window: An operator reran the job while the source file was still being copied. The loader read a partial file and published it. I would put count difference 0 and amount difference -40.00 on the break summary for as-of 2026-07-27.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0660. [Scenario] Reconciliation

**Question.** For the manual rerun window incident on 2026-07-27, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: An operator reran the job while the source file was still being copied. The loader read a partial file and published it. The proof I require is: File size grew for two minutes after the job start. The published row count matches the partial size, not the final size. I tie that evidence to the count difference of 0 and the amount difference of -40.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for manual rerun window: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0661. [Practical] Automation

**Question.** What permanent control do you add after the manual rerun window incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Load only a file that is closed: a done marker, a stable size, or an atomic rename. Do not read a growing file. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-27 numbers at a small scale: count gap 0 and amount gap -40.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled manual rerun window uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: An operator reran the job while the source file was still being copied. The loader read a partial file and published it.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0662. [Scenario] Production support

**Question.** Support calls you about manual rerun window on as-of 2026-07-27. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-27 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of -40.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: An operator reran the job while the source file was still being copied. The loader read a partial file and published it.

**Real example.** In the ticket I would write the proof line: File size grew for two minutes after the job start. The published row count matches the partial size, not the final size. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0663. [Practical] SQL

**Question.** For the manual rerun window case on 2026-07-27, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-27 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is -40.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: An operator reran the job while the source file was still being copied. The loader read a partial file and published it.

**Real example.** A confirming result for manual rerun window matches this proof: File size grew for two minutes after the job start. The published row count matches the partial size, not the final size.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0664. [Practical] pandas

**Question.** How do you implement the manual rerun window check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference -40.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: An operator reran the job while the source file was still being copied. The loader read a partial file and published it.

**Real example.** On a tiny fixture for manual rerun window, the expected evidence difference is count 0 and amount -40.00. Prevention to encode beside the test: Load only a file that is closed: a done marker, a stable size, or an atomic rename. Do not read a growing file.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0665. [Senior] Market risk and controls

**Question.** The desk asks whether the manual rerun window issue on 2026-07-27 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of -40.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: An operator reran the job while the source file was still being copied. The loader read a partial file and published it.

**Real example.** Evidence I would put on the bridge call for manual rerun window: File size grew for two minutes after the job start. The published row count matches the partial size, not the final size. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0666. [Scenario] Reconciliation

**Question.** On 2026-07-28 the done marker early case has header count 10 and detail or target count 10. Header amount is 100.00 and the compared amount is 100.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 10 minus compared count 10). The amount difference is 0.00 (header 100.00 minus compared amount 100.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case done marker early: The upstream wrote the done marker before the file flush finished. The marker was present and the last row was truncated. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-28.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0667. [Scenario] Reconciliation

**Question.** For the done marker early incident on 2026-07-28, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The upstream wrote the done marker before the file flush finished. The marker was present and the last row was truncated. The proof I require is: The last line has no newline and fails the column count. The .done file mtime is earlier than the final file mtime. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for done marker early: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0668. [Practical] Automation

**Question.** What permanent control do you add after the done marker early incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: The producer should write the file, flush, then create the marker. The consumer rejects a short last row. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-28 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled done marker early uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The upstream wrote the done marker before the file flush finished. The marker was present and the last row was truncated.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0669. [Scenario] Production support

**Question.** Support calls you about done marker early on as-of 2026-07-28. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-28 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The upstream wrote the done marker before the file flush finished. The marker was present and the last row was truncated.

**Real example.** In the ticket I would write the proof line: The last line has no newline and fails the column count. The .done file mtime is earlier than the final file mtime. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0670. [Practical] SQL

**Question.** For the done marker early case on 2026-07-28, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-28 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The upstream wrote the done marker before the file flush finished. The marker was present and the last row was truncated.

**Real example.** A confirming result for done marker early matches this proof: The last line has no newline and fails the column count. The .done file mtime is earlier than the final file mtime.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0671. [Practical] pandas

**Question.** How do you implement the done marker early check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The upstream wrote the done marker before the file flush finished. The marker was present and the last row was truncated.

**Real example.** On a tiny fixture for done marker early, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: The producer should write the file, flush, then create the marker. The consumer rejects a short last row.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0672. [Senior] Market risk and controls

**Question.** The desk asks whether the done marker early issue on 2026-07-28 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The upstream wrote the done marker before the file flush finished. The marker was present and the last row was truncated.

**Real example.** Evidence I would put on the bridge call for done marker early: The last line has no newline and fails the column count. The .done file mtime is earlier than the final file mtime. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0673. [Scenario] Reconciliation

**Question.** On 2026-07-29 the unicode normalize case has header count 2 and detail or target count 2. Header amount is 20.00 and the compared amount is 20.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is 0.00 (header 20.00 minus compared amount 20.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case unicode normalize: A book id used two Unicode forms of the same character. They look identical and fail the join. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-07-29.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0674. [Scenario] Reconciliation

**Question.** For the unicode normalize incident on 2026-07-29, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A book id used two Unicode forms of the same character. They look identical and fail the join. The proof I require is: One key is NFC and the other is NFD. They compare unequal until normalized. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for unicode normalize: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0675. [Practical] Automation

**Question.** What permanent control do you add after the unicode normalize incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Normalize identifiers to one Unicode form in the contract if the feed can contain accents. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-29 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled unicode normalize uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A book id used two Unicode forms of the same character. They look identical and fail the join.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0676. [Scenario] Production support

**Question.** Support calls you about unicode normalize on as-of 2026-07-29. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-29 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A book id used two Unicode forms of the same character. They look identical and fail the join.

**Real example.** In the ticket I would write the proof line: One key is NFC and the other is NFD. They compare unequal until normalized. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0677. [Practical] SQL

**Question.** For the unicode normalize case on 2026-07-29, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-29 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A book id used two Unicode forms of the same character. They look identical and fail the join.

**Real example.** A confirming result for unicode normalize matches this proof: One key is NFC and the other is NFD. They compare unequal until normalized.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0678. [Practical] pandas

**Question.** How do you implement the unicode normalize check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A book id used two Unicode forms of the same character. They look identical and fail the join.

**Real example.** On a tiny fixture for unicode normalize, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Normalize identifiers to one Unicode form in the contract if the feed can contain accents.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0679. [Senior] Market risk and controls

**Question.** The desk asks whether the unicode normalize issue on 2026-07-29 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A book id used two Unicode forms of the same character. They look identical and fail the join.

**Real example.** Evidence I would put on the bridge call for unicode normalize: One key is NFC and the other is NFD. They compare unequal until normalized. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0680. [Scenario] Reconciliation

**Question.** On 2026-07-30 the business calendar duplicate case has header count 1 and detail or target count 2. Header amount is 10.00 and the compared amount is 20.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is -1 (header 1 minus compared count 2). The amount difference is -10.00 (header 10.00 minus compared amount 20.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case business calendar duplicate: The calendar table has two rows for the same business date because of a bad load. A join doubled the trade. I would put count difference -1 and amount difference -10.00 on the break summary for as-of 2026-07-30.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0681. [Scenario] Reconciliation

**Question.** For the business calendar duplicate incident on 2026-07-30, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The calendar table has two rows for the same business date because of a bad load. A join doubled the trade. The proof I require is: SELECT COUNT(*) FROM calendar WHERE business_date=... returns 2. The trade row is duplicated after the join. I tie that evidence to the count difference of -1 and the amount difference of -10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for business calendar duplicate: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0682. [Practical] Automation

**Question.** What permanent control do you add after the business calendar duplicate incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: The calendar grain is unique. The trade job should fail if the calendar key is duplicated. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-30 numbers at a small scale: count gap -1 and amount gap -10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled business calendar duplicate uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The calendar table has two rows for the same business date because of a bad load. A join doubled the trade.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0683. [Scenario] Production support

**Question.** Support calls you about business calendar duplicate on as-of 2026-07-30. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-30 and not a shifted server date. I reproduce the count gap of -1 and the amount gap of -10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The calendar table has two rows for the same business date because of a bad load. A join doubled the trade.

**Real example.** In the ticket I would write the proof line: SELECT COUNT(*) FROM calendar WHERE business_date=... returns 2. The trade row is duplicated after the join. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0684. [Practical] SQL

**Question.** For the business calendar duplicate case on 2026-07-30, what is the first SQL you run, and what result would confirm the count gap of -1?

**Answer.** I filter both sides to as_of_date 2026-07-30 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is -1 and the amount gap is -10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The calendar table has two rows for the same business date because of a bad load. A join doubled the trade.

**Real example.** A confirming result for business calendar duplicate matches this proof: SELECT COUNT(*) FROM calendar WHERE business_date=... returns 2. The trade row is duplicated after the join.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0685. [Practical] pandas

**Question.** How do you implement the business calendar duplicate check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference -1 and amount difference -10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The calendar table has two rows for the same business date because of a bad load. A join doubled the trade.

**Real example.** On a tiny fixture for business calendar duplicate, the expected evidence difference is count -1 and amount -10.00. Prevention to encode beside the test: The calendar grain is unique. The trade job should fail if the calendar key is duplicated.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0686. [Senior] Market risk and controls

**Question.** The desk asks whether the business calendar duplicate issue on 2026-07-30 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of -1 or the amount gap of -10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The calendar table has two rows for the same business date because of a bad load. A join doubled the trade.

**Real example.** Evidence I would put on the bridge call for business calendar duplicate: SELECT COUNT(*) FROM calendar WHERE business_date=... returns 2. The trade row is duplicated after the join. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0687. [Scenario] Reconciliation

**Question.** On 2026-07-31 the negative tolerance case has header count 2 and detail or target count 2. Header amount is 10.00 and the compared amount is 10.50. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is -0.50 (header 10.00 minus compared amount 10.50). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case negative tolerance: A config set tolerance to -1. Every comparison failed because an absolute difference is never less than or equal to a negative number. Operators then disabled the rule. I would put count difference 0 and amount difference -0.50 on the break summary for as-of 2026-07-31.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0688. [Scenario] Reconciliation

**Question.** For the negative tolerance incident on 2026-07-31, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A config set tolerance to -1. Every comparison failed because an absolute difference is never less than or equal to a negative number. Operators then disabled the rule. The proof I require is: tolerance=-1. A true zero difference still fails the predicate abs(diff) <= -1. I tie that evidence to the count difference of 0 and the amount difference of -0.50. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for negative tolerance: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0689. [Practical] Automation

**Question.** What permanent control do you add after the negative tolerance incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Validate config. Tolerance must be >= 0. A disabled rule is a failed change, not a fix. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-07-31 numbers at a small scale: count gap 0 and amount gap -0.50. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled negative tolerance uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A config set tolerance to -1. Every comparison failed because an absolute difference is never less than or equal to a negative number. Operators then disabled the rule.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0690. [Scenario] Production support

**Question.** Support calls you about negative tolerance on as-of 2026-07-31. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-07-31 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of -0.50 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A config set tolerance to -1. Every comparison failed because an absolute difference is never less than or equal to a negative number. Operators then disabled the rule.

**Real example.** In the ticket I would write the proof line: tolerance=-1. A true zero difference still fails the predicate abs(diff) <= -1. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0691. [Practical] SQL

**Question.** For the negative tolerance case on 2026-07-31, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-07-31 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is -0.50. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A config set tolerance to -1. Every comparison failed because an absolute difference is never less than or equal to a negative number. Operators then disabled the rule.

**Real example.** A confirming result for negative tolerance matches this proof: tolerance=-1. A true zero difference still fails the predicate abs(diff) <= -1.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0692. [Practical] pandas

**Question.** How do you implement the negative tolerance check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference -0.50. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A config set tolerance to -1. Every comparison failed because an absolute difference is never less than or equal to a negative number. Operators then disabled the rule.

**Real example.** On a tiny fixture for negative tolerance, the expected evidence difference is count 0 and amount -0.50. Prevention to encode beside the test: Validate config. Tolerance must be >= 0. A disabled rule is a failed change, not a fix.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0693. [Senior] Market risk and controls

**Question.** The desk asks whether the negative tolerance issue on 2026-07-31 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of -0.50 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A config set tolerance to -1. Every comparison failed because an absolute difference is never less than or equal to a negative number. Operators then disabled the rule.

**Real example.** Evidence I would put on the bridge call for negative tolerance: tolerance=-1. A true zero difference still fails the predicate abs(diff) <= -1. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0694. [Scenario] Reconciliation

**Question.** On 2026-08-03 the sample pass rate case has header count 1000 and detail or target count 1000. Header amount is 100000.00 and the compared amount is 90000.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1000 minus compared count 1000). The amount difference is 10000.00 (header 100000.00 minus compared amount 90000.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case sample pass rate: A check sampled 10 rows, saw them match, and marked the rule passed. The missing money was in rows that were not sampled. I would put count difference 0 and amount difference 10000.00 on the break summary for as-of 2026-08-03.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0695. [Scenario] Reconciliation

**Question.** For the sample pass rate incident on 2026-08-03, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A check sampled 10 rows, saw them match, and marked the rule passed. The missing money was in rows that were not sampled. The proof I require is: Ten sampled keys match. The full sum is short by 10000. One book is entirely absent. I tie that evidence to the count difference of 0 and the amount difference of 10000.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for sample pass rate: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0696. [Practical] Automation

**Question.** What permanent control do you add after the sample pass rate incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Population controls are not sampled. Sampling is for manual review after the full control runs. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-03 numbers at a small scale: count gap 0 and amount gap 10000.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled sample pass rate uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A check sampled 10 rows, saw them match, and marked the rule passed. The missing money was in rows that were not sampled.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0697. [Scenario] Production support

**Question.** Support calls you about sample pass rate on as-of 2026-08-03. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-03 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 10000.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A check sampled 10 rows, saw them match, and marked the rule passed. The missing money was in rows that were not sampled.

**Real example.** In the ticket I would write the proof line: Ten sampled keys match. The full sum is short by 10000. One book is entirely absent. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0698. [Practical] SQL

**Question.** For the sample pass rate case on 2026-08-03, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-03 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 10000.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A check sampled 10 rows, saw them match, and marked the rule passed. The missing money was in rows that were not sampled.

**Real example.** A confirming result for sample pass rate matches this proof: Ten sampled keys match. The full sum is short by 10000. One book is entirely absent.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0699. [Practical] pandas

**Question.** How do you implement the sample pass rate check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 10000.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A check sampled 10 rows, saw them match, and marked the rule passed. The missing money was in rows that were not sampled.

**Real example.** On a tiny fixture for sample pass rate, the expected evidence difference is count 0 and amount 10000.00. Prevention to encode beside the test: Population controls are not sampled. Sampling is for manual review after the full control runs.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0700. [Senior] Market risk and controls

**Question.** The desk asks whether the sample pass rate issue on 2026-08-03 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 10000.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A check sampled 10 rows, saw them match, and marked the rule passed. The missing money was in rows that were not sampled.

**Real example.** Evidence I would put on the bridge call for sample pass rate: Ten sampled keys match. The full sum is short by 10000. One book is entirely absent. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0701. [Scenario] Reconciliation

**Question.** On 2026-08-04 the cached dataframe case has header count 10 and detail or target count 10. Header amount is 100.00 and the compared amount is 80.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 10 minus compared count 10). The amount difference is 20.00 (header 100.00 minus compared amount 80.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case cached dataframe: A long-running service cached yesterday's dataframe and compared today's file to it after a reload request that did not clear the cache. I would put count difference 0 and amount difference 20.00 on the break summary for as-of 2026-08-04.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0702. [Scenario] Reconciliation

**Question.** For the cached dataframe incident on 2026-08-04, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: A long-running service cached yesterday's dataframe and compared today's file to it after a reload request that did not clear the cache. The proof I require is: The log shows cache_hit=true and cache_as_of=2026-08-03 while the argument is 2026-08-04. I tie that evidence to the count difference of 0 and the amount difference of 20.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for cached dataframe: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0703. [Practical] Automation

**Question.** What permanent control do you add after the cached dataframe incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Key the cache by as-of date and input checksum, or do not cache official compares. Log the cache key. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-04 numbers at a small scale: count gap 0 and amount gap 20.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled cached dataframe uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: A long-running service cached yesterday's dataframe and compared today's file to it after a reload request that did not clear the cache.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0704. [Scenario] Production support

**Question.** Support calls you about cached dataframe on as-of 2026-08-04. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-04 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 20.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: A long-running service cached yesterday's dataframe and compared today's file to it after a reload request that did not clear the cache.

**Real example.** In the ticket I would write the proof line: The log shows cache_hit=true and cache_as_of=2026-08-03 while the argument is 2026-08-04. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0705. [Practical] SQL

**Question.** For the cached dataframe case on 2026-08-04, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-04 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 20.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: A long-running service cached yesterday's dataframe and compared today's file to it after a reload request that did not clear the cache.

**Real example.** A confirming result for cached dataframe matches this proof: The log shows cache_hit=true and cache_as_of=2026-08-03 while the argument is 2026-08-04.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0706. [Practical] pandas

**Question.** How do you implement the cached dataframe check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 20.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: A long-running service cached yesterday's dataframe and compared today's file to it after a reload request that did not clear the cache.

**Real example.** On a tiny fixture for cached dataframe, the expected evidence difference is count 0 and amount 20.00. Prevention to encode beside the test: Key the cache by as-of date and input checksum, or do not cache official compares. Log the cache key.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0707. [Senior] Market risk and controls

**Question.** The desk asks whether the cached dataframe issue on 2026-08-04 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 20.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: A long-running service cached yesterday's dataframe and compared today's file to it after a reload request that did not clear the cache.

**Real example.** Evidence I would put on the bridge call for cached dataframe: The log shows cache_hit=true and cache_as_of=2026-08-03 while the argument is 2026-08-04. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0708. [Scenario] Reconciliation

**Question.** On 2026-08-05 the wrong book map version case has header count 6 and detail or target count 6. Header amount is 60.00 and the compared amount is 60.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 6 minus compared count 6). The amount difference is 0.00 (header 60.00 minus compared amount 60.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case wrong book map version: Amounts tie at firm level. A book remap effective tomorrow was applied today, so desk totals moved. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-08-05.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0709. [Scenario] Reconciliation

**Question.** For the wrong book map version incident on 2026-08-05, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Amounts tie at firm level. A book remap effective tomorrow was applied today, so desk totals moved. The proof I require is: map version effective_date is 2026-08-06. The job picked the max version instead of the version effective on the as-of date. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for wrong book map version: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0710. [Practical] Automation

**Question.** What permanent control do you add after the wrong book map version incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Select reference data effective on the as-of date. Test a future-dated map. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-05 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled wrong book map version uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Amounts tie at firm level. A book remap effective tomorrow was applied today, so desk totals moved.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0711. [Scenario] Production support

**Question.** Support calls you about wrong book map version on as-of 2026-08-05. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-05 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Amounts tie at firm level. A book remap effective tomorrow was applied today, so desk totals moved.

**Real example.** In the ticket I would write the proof line: map version effective_date is 2026-08-06. The job picked the max version instead of the version effective on the as-of date. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0712. [Practical] SQL

**Question.** For the wrong book map version case on 2026-08-05, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-05 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Amounts tie at firm level. A book remap effective tomorrow was applied today, so desk totals moved.

**Real example.** A confirming result for wrong book map version matches this proof: map version effective_date is 2026-08-06. The job picked the max version instead of the version effective on the as-of date.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0713. [Practical] pandas

**Question.** How do you implement the wrong book map version check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Amounts tie at firm level. A book remap effective tomorrow was applied today, so desk totals moved.

**Real example.** On a tiny fixture for wrong book map version, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Select reference data effective on the as-of date. Test a future-dated map.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0714. [Senior] Market risk and controls

**Question.** The desk asks whether the wrong book map version issue on 2026-08-05 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Amounts tie at firm level. A book remap effective tomorrow was applied today, so desk totals moved.

**Real example.** Evidence I would put on the bridge call for wrong book map version: map version effective_date is 2026-08-06. The job picked the max version instead of the version effective on the as-of date. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0715. [Scenario] Reconciliation

**Question.** On 2026-08-06 the pnl versus notional case has header count 4 and detail or target count 4. Header amount is 400.00 and the compared amount is 12.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 4 minus compared count 4). The amount difference is 388.00 (header 400.00 minus compared amount 12.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case pnl versus notional: The reconcile compared trade notional to P&L. They are different measures and will not tie. I would put count difference 0 and amount difference 388.00 on the break summary for as-of 2026-08-06.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0716. [Scenario] Reconciliation

**Question.** For the pnl versus notional incident on 2026-08-06, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The reconcile compared trade notional to P&L. They are different measures and will not tie. The proof I require is: Source field is notional. Target field is daily_pnl. The names were aliased to amount in both extracts. I tie that evidence to the count difference of 0 and the amount difference of 388.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for pnl versus notional: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0717. [Practical] Automation

**Question.** What permanent control do you add after the pnl versus notional incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Label measures. Reconcile notional to notional and P&L to the finance P&L feed. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-06 numbers at a small scale: count gap 0 and amount gap 388.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled pnl versus notional uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The reconcile compared trade notional to P&L. They are different measures and will not tie.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0718. [Scenario] Production support

**Question.** Support calls you about pnl versus notional on as-of 2026-08-06. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-06 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 388.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The reconcile compared trade notional to P&L. They are different measures and will not tie.

**Real example.** In the ticket I would write the proof line: Source field is notional. Target field is daily_pnl. The names were aliased to amount in both extracts. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0719. [Practical] SQL

**Question.** For the pnl versus notional case on 2026-08-06, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-06 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 388.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The reconcile compared trade notional to P&L. They are different measures and will not tie.

**Real example.** A confirming result for pnl versus notional matches this proof: Source field is notional. Target field is daily_pnl. The names were aliased to amount in both extracts.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0720. [Practical] pandas

**Question.** How do you implement the pnl versus notional check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 388.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The reconcile compared trade notional to P&L. They are different measures and will not tie.

**Real example.** On a tiny fixture for pnl versus notional, the expected evidence difference is count 0 and amount 388.00. Prevention to encode beside the test: Label measures. Reconcile notional to notional and P&L to the finance P&L feed.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0721. [Senior] Market risk and controls

**Question.** The desk asks whether the pnl versus notional issue on 2026-08-06 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 388.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The reconcile compared trade notional to P&L. They are different measures and will not tie.

**Real example.** Evidence I would put on the bridge call for pnl versus notional: Source field is notional. Target field is daily_pnl. The names were aliased to amount in both extracts. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0722. [Scenario] Reconciliation

**Question.** On 2026-08-07 the var input versus output case has header count 4 and detail or target count 4. Header amount is 400.00 and the compared amount is 25.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 4 minus compared count 4). The amount difference is 375.00 (header 400.00 minus compared amount 25.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case var input versus output: An analyst asked the data check to assert that VaR equals notional. VaR is a model output, not the position amount. I would put count difference 0 and amount difference 375.00 on the break summary for as-of 2026-08-07.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0723. [Scenario] Reconciliation

**Question.** For the var input versus output incident on 2026-08-07, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: An analyst asked the data check to assert that VaR equals notional. VaR is a model output, not the position amount. The proof I require is: Notional is 400. Historical VaR for the book is 25. Both can be correct. I tie that evidence to the count difference of 0 and the amount difference of 375.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for var input versus output: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0724. [Practical] Automation

**Question.** What permanent control do you add after the var input versus output incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reconcile VaR inputs to their sources. Compare VaR only to a prior official VaR or to a model benchmark with a business owner, and explain population changes first. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-07 numbers at a small scale: count gap 0 and amount gap 375.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled var input versus output uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: An analyst asked the data check to assert that VaR equals notional. VaR is a model output, not the position amount.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0725. [Scenario] Production support

**Question.** Support calls you about var input versus output on as-of 2026-08-07. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-07 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 375.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: An analyst asked the data check to assert that VaR equals notional. VaR is a model output, not the position amount.

**Real example.** In the ticket I would write the proof line: Notional is 400. Historical VaR for the book is 25. Both can be correct. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0726. [Practical] SQL

**Question.** For the var input versus output case on 2026-08-07, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-07 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 375.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: An analyst asked the data check to assert that VaR equals notional. VaR is a model output, not the position amount.

**Real example.** A confirming result for var input versus output matches this proof: Notional is 400. Historical VaR for the book is 25. Both can be correct.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0727. [Practical] pandas

**Question.** How do you implement the var input versus output check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 375.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: An analyst asked the data check to assert that VaR equals notional. VaR is a model output, not the position amount.

**Real example.** On a tiny fixture for var input versus output, the expected evidence difference is count 0 and amount 375.00. Prevention to encode beside the test: Reconcile VaR inputs to their sources. Compare VaR only to a prior official VaR or to a model benchmark with a business owner, and explain population changes first.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0728. [Senior] Market risk and controls

**Question.** The desk asks whether the var input versus output issue on 2026-08-07 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 375.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: An analyst asked the data check to assert that VaR equals notional. VaR is a model output, not the position amount.

**Real example.** Evidence I would put on the bridge call for var input versus output: Notional is 400. Historical VaR for the book is 25. Both can be correct. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0729. [Scenario] Reconciliation

**Question.** On 2026-08-10 the frtb desk drop case has header count 50 and detail or target count 47. Header amount is 5000.00 and the compared amount is 4700.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 3 (header 50 minus compared count 47). The amount difference is 300.00 (header 5000.00 minus compared amount 4700.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case frtb desk drop: Three desks fell out of an FRTB sensitivity file after a scope table update. Capital data is short and the model did not error. I would put count difference 3 and amount difference 300.00 on the break summary for as-of 2026-08-10.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0730. [Scenario] Reconciliation

**Question.** For the frtb desk drop incident on 2026-08-10, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Three desks fell out of an FRTB sensitivity file after a scope table update. Capital data is short and the model did not error. The proof I require is: scope table no longer lists desks D1, D2, and D3. Their trades remain in the position mart. I tie that evidence to the count difference of 3 and the amount difference of 300.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for frtb desk drop: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0731. [Practical] Automation

**Question.** What permanent control do you add after the frtb desk drop incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: For an official capital extract, in-scope desks must be complete versus the approved scope list. A silent drop fails the run. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-10 numbers at a small scale: count gap 3 and amount gap 300.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled frtb desk drop uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Three desks fell out of an FRTB sensitivity file after a scope table update. Capital data is short and the model did not error.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0732. [Scenario] Production support

**Question.** Support calls you about frtb desk drop on as-of 2026-08-10. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-10 and not a shifted server date. I reproduce the count gap of 3 and the amount gap of 300.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Three desks fell out of an FRTB sensitivity file after a scope table update. Capital data is short and the model did not error.

**Real example.** In the ticket I would write the proof line: scope table no longer lists desks D1, D2, and D3. Their trades remain in the position mart. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0733. [Practical] SQL

**Question.** For the frtb desk drop case on 2026-08-10, what is the first SQL you run, and what result would confirm the count gap of 3?

**Answer.** I filter both sides to as_of_date 2026-08-10 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 3 and the amount gap is 300.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Three desks fell out of an FRTB sensitivity file after a scope table update. Capital data is short and the model did not error.

**Real example.** A confirming result for frtb desk drop matches this proof: scope table no longer lists desks D1, D2, and D3. Their trades remain in the position mart.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0734. [Practical] pandas

**Question.** How do you implement the frtb desk drop check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 3 and amount difference 300.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Three desks fell out of an FRTB sensitivity file after a scope table update. Capital data is short and the model did not error.

**Real example.** On a tiny fixture for frtb desk drop, the expected evidence difference is count 3 and amount 300.00. Prevention to encode beside the test: For an official capital extract, in-scope desks must be complete versus the approved scope list. A silent drop fails the run.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0735. [Senior] Market risk and controls

**Question.** The desk asks whether the frtb desk drop issue on 2026-08-10 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 3 or the amount gap of 300.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Three desks fell out of an FRTB sensitivity file after a scope table update. Capital data is short and the model did not error.

**Real example.** Evidence I would put on the bridge call for frtb desk drop: scope table no longer lists desks D1, D2, and D3. Their trades remain in the position mart. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0736. [Scenario] Reconciliation

**Question.** On 2026-08-11 the double fx case has header count 2 and detail or target count 2. Header amount is 100.00 and the compared amount is 85.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is 15.00 (header 100.00 minus compared amount 85.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case double fx: USD amounts were converted from USD to USD again using the EURUSD rate. I would put count difference 0 and amount difference 15.00 on the break summary for as-of 2026-08-11.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0737. [Scenario] Reconciliation

**Question.** For the double fx incident on 2026-08-11, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: USD amounts were converted from USD to USD again using the EURUSD rate. The proof I require is: Source currency is USD. A second conversion multiplied by 0.85. I tie that evidence to the count difference of 0 and the amount difference of 15.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for double fx: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0738. [Practical] Automation

**Question.** What permanent control do you add after the double fx incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Convert only when source currency differs from the target currency. Test a USD row that must stay unchanged. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-11 numbers at a small scale: count gap 0 and amount gap 15.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled double fx uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: USD amounts were converted from USD to USD again using the EURUSD rate.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0739. [Scenario] Production support

**Question.** Support calls you about double fx on as-of 2026-08-11. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-11 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 15.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: USD amounts were converted from USD to USD again using the EURUSD rate.

**Real example.** In the ticket I would write the proof line: Source currency is USD. A second conversion multiplied by 0.85. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0740. [Practical] SQL

**Question.** For the double fx case on 2026-08-11, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-11 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 15.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: USD amounts were converted from USD to USD again using the EURUSD rate.

**Real example.** A confirming result for double fx matches this proof: Source currency is USD. A second conversion multiplied by 0.85.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0741. [Practical] pandas

**Question.** How do you implement the double fx check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 15.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: USD amounts were converted from USD to USD again using the EURUSD rate.

**Real example.** On a tiny fixture for double fx, the expected evidence difference is count 0 and amount 15.00. Prevention to encode beside the test: Convert only when source currency differs from the target currency. Test a USD row that must stay unchanged.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0742. [Senior] Market risk and controls

**Question.** The desk asks whether the double fx issue on 2026-08-11 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 15.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: USD amounts were converted from USD to USD again using the EURUSD rate.

**Real example.** Evidence I would put on the bridge call for double fx: Source currency is USD. A second conversion multiplied by 0.85. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0743. [Scenario] Reconciliation

**Question.** On 2026-08-12 the quantity price notional case has header count 1 and detail or target count 1. Header amount is 1000.00 and the compared amount is 10.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 1 minus compared count 1). The amount difference is 990.00 (header 1000.00 minus compared amount 10.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case quantity price notional: Target notional was computed as quantity times price with the price in cents. I would put count difference 0 and amount difference 990.00 on the break summary for as-of 2026-08-12.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0744. [Scenario] Reconciliation

**Question.** For the quantity price notional incident on 2026-08-12, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Target notional was computed as quantity times price with the price in cents. The proof I require is: quantity 10 and price 100 dollars should be 1000. The loader used price 1.00 because a cent field was divided twice. I tie that evidence to the count difference of 0 and the amount difference of 990.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for quantity price notional: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0745. [Practical] Automation

**Question.** What permanent control do you add after the quantity price notional incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Reconcile the components: quantity, price, and notional. A formula check catches a unit error the sum of one row cannot explain by itself. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-12 numbers at a small scale: count gap 0 and amount gap 990.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled quantity price notional uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Target notional was computed as quantity times price with the price in cents.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0746. [Scenario] Production support

**Question.** Support calls you about quantity price notional on as-of 2026-08-12. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-12 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 990.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Target notional was computed as quantity times price with the price in cents.

**Real example.** In the ticket I would write the proof line: quantity 10 and price 100 dollars should be 1000. The loader used price 1.00 because a cent field was divided twice. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0747. [Practical] SQL

**Question.** For the quantity price notional case on 2026-08-12, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-12 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 990.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Target notional was computed as quantity times price with the price in cents.

**Real example.** A confirming result for quantity price notional matches this proof: quantity 10 and price 100 dollars should be 1000. The loader used price 1.00 because a cent field was divided twice.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0748. [Practical] pandas

**Question.** How do you implement the quantity price notional check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 990.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Target notional was computed as quantity times price with the price in cents.

**Real example.** On a tiny fixture for quantity price notional, the expected evidence difference is count 0 and amount 990.00. Prevention to encode beside the test: Reconcile the components: quantity, price, and notional. A formula check catches a unit error the sum of one row cannot explain by itself.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0749. [Senior] Market risk and controls

**Question.** The desk asks whether the quantity price notional issue on 2026-08-12 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 990.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Target notional was computed as quantity times price with the price in cents.

**Real example.** Evidence I would put on the bridge call for quantity price notional: quantity 10 and price 100 dollars should be 1000. The loader used price 1.00 because a cent field was divided twice. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0750. [Scenario] Reconciliation

**Question.** On 2026-08-13 the blank versus zero case has header count 3 and detail or target count 3. Header amount is 0.00 and the compared amount is 0.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 3 minus compared count 3). The amount difference is 0.00 (header 0.00 minus compared amount 0.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case blank versus zero: Three rows have blank notional on the source and zero on the target. The sum matches and the meaning does not: blank was unknown, zero was a real zero. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-08-13.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0751. [Scenario] Reconciliation

**Question.** For the blank versus zero incident on 2026-08-13, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: Three rows have blank notional on the source and zero on the target. The sum matches and the meaning does not: blank was unknown, zero was a real zero. The proof I require is: Source raw values are empty strings. Target stores 0. A later average treats them as observed zeros. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for blank versus zero: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0752. [Practical] Automation

**Question.** What permanent control do you add after the blank versus zero incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Map blank to null. Let zero stay zero. Assert they are not collapsed unless the spec says so. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-13 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled blank versus zero uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: Three rows have blank notional on the source and zero on the target. The sum matches and the meaning does not: blank was unknown, zero was a real zero.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0753. [Scenario] Production support

**Question.** Support calls you about blank versus zero on as-of 2026-08-13. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-13 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: Three rows have blank notional on the source and zero on the target. The sum matches and the meaning does not: blank was unknown, zero was a real zero.

**Real example.** In the ticket I would write the proof line: Source raw values are empty strings. Target stores 0. A later average treats them as observed zeros. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0754. [Practical] SQL

**Question.** For the blank versus zero case on 2026-08-13, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-13 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: Three rows have blank notional on the source and zero on the target. The sum matches and the meaning does not: blank was unknown, zero was a real zero.

**Real example.** A confirming result for blank versus zero matches this proof: Source raw values are empty strings. Target stores 0. A later average treats them as observed zeros.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0755. [Practical] pandas

**Question.** How do you implement the blank versus zero check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: Three rows have blank notional on the source and zero on the target. The sum matches and the meaning does not: blank was unknown, zero was a real zero.

**Real example.** On a tiny fixture for blank versus zero, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Map blank to null. Let zero stay zero. Assert they are not collapsed unless the spec says so.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0756. [Senior] Market risk and controls

**Question.** The desk asks whether the blank versus zero issue on 2026-08-13 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: Three rows have blank notional on the source and zero on the target. The sum matches and the meaning does not: blank was unknown, zero was a real zero.

**Real example.** Evidence I would put on the bridge call for blank versus zero: Source raw values are empty strings. Target stores 0. A later average treats them as observed zeros. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0757. [Scenario] Reconciliation

**Question.** On 2026-08-14 the rule disabled in prod case has header count 10 and detail or target count 9. Header amount is 100.00 and the compared amount is 90.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 10 minus compared count 9). The amount difference is 10.00 (header 100.00 minus compared amount 90.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case rule disabled in prod: The duplicate rule was disabled in production config after a noisy test. A real duplicate then published. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-08-14.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0758. [Scenario] Reconciliation

**Question.** For the rule disabled in prod incident on 2026-08-14, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The duplicate rule was disabled in production config after a noisy test. A real duplicate then published. The proof I require is: Config shows R-KEY-002 enabled=false in prod and true in UAT. Two rows share trade_id T-4. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for rule disabled in prod: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0759. [Practical] Automation

**Question.** What permanent control do you add after the rule disabled in prod incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: A production change that disables a fail rule needs the same review as a code change. Alert if a rule present in UAT is absent in prod. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-14 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled rule disabled in prod uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The duplicate rule was disabled in production config after a noisy test. A real duplicate then published.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0760. [Scenario] Production support

**Question.** Support calls you about rule disabled in prod on as-of 2026-08-14. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-14 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The duplicate rule was disabled in production config after a noisy test. A real duplicate then published.

**Real example.** In the ticket I would write the proof line: Config shows R-KEY-002 enabled=false in prod and true in UAT. Two rows share trade_id T-4. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0761. [Practical] SQL

**Question.** For the rule disabled in prod case on 2026-08-14, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-08-14 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The duplicate rule was disabled in production config after a noisy test. A real duplicate then published.

**Real example.** A confirming result for rule disabled in prod matches this proof: Config shows R-KEY-002 enabled=false in prod and true in UAT. Two rows share trade_id T-4.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0762. [Practical] pandas

**Question.** How do you implement the rule disabled in prod check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The duplicate rule was disabled in production config after a noisy test. A real duplicate then published.

**Real example.** On a tiny fixture for rule disabled in prod, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: A production change that disables a fail rule needs the same review as a code change. Alert if a rule present in UAT is absent in prod.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0763. [Senior] Market risk and controls

**Question.** The desk asks whether the rule disabled in prod issue on 2026-08-14 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The duplicate rule was disabled in production config after a noisy test. A real duplicate then published.

**Real example.** Evidence I would put on the bridge call for rule disabled in prod: Config shows R-KEY-002 enabled=false in prod and true in UAT. Two rows share trade_id T-4. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0764. [Scenario] Reconciliation

**Question.** On 2026-08-17 the fixture too clean case has header count 2 and detail or target count 2. Header amount is 2.00 and the compared amount is 2.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 0 (header 2 minus compared count 2). The amount difference is 0.00 (header 2.00 minus compared amount 2.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case fixture too clean: All tests used already-trimmed keys. Production sent padded keys and the job failed only in production. I would put count difference 0 and amount difference 0.00 on the break summary for as-of 2026-08-17.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0765. [Scenario] Reconciliation

**Question.** For the fixture too clean incident on 2026-08-17, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: All tests used already-trimmed keys. Production sent padded keys and the job failed only in production. The proof I require is: The fixture trade_id values are 'A' and 'B'. Production sent 'A '. I tie that evidence to the count difference of 0 and the amount difference of 0.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for fixture too clean: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0766. [Practical] Automation

**Question.** What permanent control do you add after the fixture too clean incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Fixtures should include dirty real patterns: spaces, leading zeros, nulls, duplicate keys, and a missing file. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-17 numbers at a small scale: count gap 0 and amount gap 0.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled fixture too clean uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: All tests used already-trimmed keys. Production sent padded keys and the job failed only in production.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0767. [Scenario] Production support

**Question.** Support calls you about fixture too clean on as-of 2026-08-17. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-17 and not a shifted server date. I reproduce the count gap of 0 and the amount gap of 0.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: All tests used already-trimmed keys. Production sent padded keys and the job failed only in production.

**Real example.** In the ticket I would write the proof line: The fixture trade_id values are 'A' and 'B'. Production sent 'A '. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0768. [Practical] SQL

**Question.** For the fixture too clean case on 2026-08-17, what is the first SQL you run, and what result would confirm the count gap of 0?

**Answer.** I filter both sides to as_of_date 2026-08-17 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 0 and the amount gap is 0.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: All tests used already-trimmed keys. Production sent padded keys and the job failed only in production.

**Real example.** A confirming result for fixture too clean matches this proof: The fixture trade_id values are 'A' and 'B'. Production sent 'A '.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0769. [Practical] pandas

**Question.** How do you implement the fixture too clean check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 0 and amount difference 0.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: All tests used already-trimmed keys. Production sent padded keys and the job failed only in production.

**Real example.** On a tiny fixture for fixture too clean, the expected evidence difference is count 0 and amount 0.00. Prevention to encode beside the test: Fixtures should include dirty real patterns: spaces, leading zeros, nulls, duplicate keys, and a missing file.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0770. [Senior] Market risk and controls

**Question.** The desk asks whether the fixture too clean issue on 2026-08-17 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 0 or the amount gap of 0.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: All tests used already-trimmed keys. Production sent padded keys and the job failed only in production.

**Real example.** Evidence I would put on the bridge call for fixture too clean: The fixture trade_id values are 'A' and 'B'. Production sent 'A '. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0771. [Scenario] Reconciliation

**Question.** On 2026-08-18 the log only sample case has header count 100 and detail or target count 90. Header amount is 1000.00 and the compared amount is 900.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 10 (header 100 minus compared count 90). The amount difference is 100.00 (header 1000.00 minus compared amount 900.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case log only sample: The log printed 'missing keys exist' without the count or a sample. Support could not see whether the break was 1 row or 10. I would put count difference 10 and amount difference 100.00 on the break summary for as-of 2026-08-18.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0772. [Scenario] Reconciliation

**Question.** For the log only sample incident on 2026-08-18, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: The log printed 'missing keys exist' without the count or a sample. Support could not see whether the break was 1 row or 10. The proof I require is: The break table has 10 keys. The log line has no break_count. I tie that evidence to the count difference of 10 and the amount difference of 100.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for log only sample: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0773. [Practical] Automation

**Question.** What permanent control do you add after the log only sample incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Log the count and a small sample, and write the full key list to the evidence table. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-18 numbers at a small scale: count gap 10 and amount gap 100.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled log only sample uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: The log printed 'missing keys exist' without the count or a sample. Support could not see whether the break was 1 row or 10.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0774. [Scenario] Production support

**Question.** Support calls you about log only sample on as-of 2026-08-18. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-18 and not a shifted server date. I reproduce the count gap of 10 and the amount gap of 100.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: The log printed 'missing keys exist' without the count or a sample. Support could not see whether the break was 1 row or 10.

**Real example.** In the ticket I would write the proof line: The break table has 10 keys. The log line has no break_count. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0775. [Practical] SQL

**Question.** For the log only sample case on 2026-08-18, what is the first SQL you run, and what result would confirm the count gap of 10?

**Answer.** I filter both sides to as_of_date 2026-08-18 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 10 and the amount gap is 100.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: The log printed 'missing keys exist' without the count or a sample. Support could not see whether the break was 1 row or 10.

**Real example.** A confirming result for log only sample matches this proof: The break table has 10 keys. The log line has no break_count.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0776. [Practical] pandas

**Question.** How do you implement the log only sample check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 10 and amount difference 100.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: The log printed 'missing keys exist' without the count or a sample. Support could not see whether the break was 1 row or 10.

**Real example.** On a tiny fixture for log only sample, the expected evidence difference is count 10 and amount 100.00. Prevention to encode beside the test: Log the count and a small sample, and write the full key list to the evidence table.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0777. [Senior] Market risk and controls

**Question.** The desk asks whether the log only sample issue on 2026-08-18 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 10 or the amount gap of 100.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: The log printed 'missing keys exist' without the count or a sample. Support could not see whether the break was 1 row or 10.

**Real example.** Evidence I would put on the bridge call for log only sample: The break table has 10 keys. The log line has no break_count. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?

## Q0778. [Scenario] Reconciliation

**Question.** On 2026-08-19 the human override case has header count 10 and detail or target count 9. Header amount is 100.00 and the compared amount is 90.00. What do you report before you explain it?

**Answer.** I report the control totals before I accept any story. The count difference is 1 (header 10 minus compared count 9). The amount difference is 10.00 (header 100.00 minus compared amount 90.00). A zero on one side is still a break if the other side is non-zero. I do not net this away with a tolerance. I then test whether the documented cause accounts for both numbers exactly.

**Real example.** Case human override: An operator passed the batch with a comment 'known issue' and no ticket. The missing trade was a new defect, not the known one. I would put count difference 1 and amount difference 10.00 on the break summary for as-of 2026-08-19.

**Follow-up.** Which difference is allowed to sit inside a penny tolerance, and which is not?

## Q0779. [Scenario] Reconciliation

**Question.** For the human override incident on 2026-08-19, how do you prove the cause instead of stopping at the control-total gap?

**Answer.** The suspected cause is: An operator passed the batch with a comment 'known issue' and no ticket. The missing trade was a new defect, not the known one. The proof I require is: The override comment is free text. The missing key T-9 is not on the approved-adjustment list. I tie that evidence to the count difference of 1 and the amount difference of 10.00. If the evidence is short of either number, the remainder stays an open break. I record the as-of date, the keys, and the source of the proof on the evidence row.

**Real example.** Worked proof for human override: start at the header, then the detail, then the reject or mart query named in the proof. Do not rewrite the loader until those numbers tie.

**Follow-up.** What would you do if the evidence explained the count and left part of the amount open?

## Q0780. [Practical] Automation

**Question.** What permanent control do you add after the human override incident so the same break is not diagnosed by hand next month?

**Answer.** Prevention for this pattern: Overrides cite a ticket and a key list. The job still records the original fail. A blanket override cannot close an unnamed key. I would implement it as a named rule with a grain, a fail severity on official runs, a logged break count, and a pytest fixture that reproduces the 2026-08-19 numbers at a small scale: count gap 1 and amount gap 10.00. The job exits 1 when that rule fails.

**Real example.** A regression fixture titled human override uses a tiny file with the same defect shape, not the full production file. The expected evidence states the cause in one line: An operator passed the batch with a comment 'known issue' and no ticket. The missing trade was a new defect, not the known one.

**Follow-up.** Where would you keep the tolerance or the population rule so a future change is reviewed?

## Q0781. [Scenario] Production support

**Question.** Support calls you about human override on as-of 2026-08-19. What are the first facts you collect, and when is a rerun safe?

**Answer.** I collect the run_id, package version, file arrival time, exit code, and the first failing rule. I confirm the business date is 2026-08-19 and not a shifted server date. I reproduce the count gap of 1 and the amount gap of 10.00 from the system of record. A rerun is safe only after the load for that date is idempotent or I have deleted that date's partial output in one reviewed step. The cause to verify before rerun: An operator passed the batch with a comment 'known issue' and no ticket. The missing trade was a new defect, not the known one.

**Real example.** In the ticket I would write the proof line: The override comment is free text. The missing key T-9 is not on the approved-adjustment list. I would not attach a screenshot as the only evidence.

**Follow-up.** What do you add to the runbook after this call?

## Q0782. [Practical] SQL

**Question.** For the human override case on 2026-08-19, what is the first SQL you run, and what result would confirm the count gap of 1?

**Answer.** I filter both sides to as_of_date 2026-08-19 and compare COUNT(*), COUNT(trade_id), COUNT(DISTINCT trade_id), and SUM(notional). The count gap to explain is 1 and the amount gap is 10.00. If the grain is not unique I stop and list duplicate keys before any amount join. I use NOT EXISTS or a full outer join for missing keys, not an inner join and not NOT IN. The cause I am trying to confirm is: An operator passed the batch with a comment 'known issue' and no ticket. The missing trade was a new defect, not the known one.

**Real example.** A confirming result for human override matches this proof: The override comment is free text. The missing key T-9 is not on the approved-adjustment list.

**Follow-up.** Which predicate must sit in the ON clause if you use a left join?

## Q0783. [Practical] pandas

**Question.** How do you implement the human override check in pandas without letting dtype inference hide the defect?

**Answer.** I read identifiers as strings and notional as strings, then convert notional with Decimal. I assert the key is unique before an outer merge with indicator=True. For this case the control totals should show count difference 1 and amount difference 10.00. I trim keys before the match. I write left_only, right_only, and amount breaks to an evidence frame and I do not coerce bad tokens to zero. The business cause to represent in the fixture is: An operator passed the batch with a comment 'known issue' and no ticket. The missing trade was a new defect, not the known one.

**Real example.** On a tiny fixture for human override, the expected evidence difference is count 1 and amount 10.00. Prevention to encode beside the test: Overrides cite a ticket and a key list. The job still records the original fail. A blanket override cannot close an unnamed key.

**Follow-up.** What happens if you merge before the duplicate check?

## Q0784. [Senior] Market risk and controls

**Question.** The desk asks whether the human override issue on 2026-08-19 can flow into an official VaR or FRTB extract. What do you allow?

**Answer.** I do not publish an official number while the count gap of 1 or the amount gap of 10.00 is unexplained or is an in-scope population miss. VaR and FRTB consume positions, mappings, and sensitivities. A wrong population makes those outputs untrustworthy even when the model code is fine. Indicative output may exist only if it is labeled indicative and cannot be copied into the official store. The facts I would show the desk are: An operator passed the batch with a comment 'known issue' and no ticket. The missing trade was a new defect, not the known one.

**Real example.** Evidence I would put on the bridge call for human override: The override comment is free text. The missing key T-9 is not on the approved-adjustment list. I would say the official publish stays blocked until this ties or a named, ticketed adjustment covers the exact remainder.

**Follow-up.** What would you reconcile before discussing a model-parameter change?
