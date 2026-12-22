# Practice questions (100)

Each item has an answer, a real example, and a follow-up. Say the answer before you read it.

## Q0001. [Foundation] Glossary

**Question.** What does 'as-of date' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The business date the snapshot belongs to, not the time the job happened to run. In a sentence: I would name 'as-of date' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'as-of date' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'as-of date'?

## Q0002. [Practical] Glossary

**Question.** Give a production failure that the term 'as-of date' helps you describe, and the control you would add.

**Answer.** 'as-of date' matters because The business date the snapshot belongs to, not the time the job happened to run. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'as-of date' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0003. [Foundation] Glossary

**Question.** What does 'grain' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The key at which a row or a check is unique, such as as-of date plus trade_id. In a sentence: I would name 'grain' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'grain' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'grain'?

## Q0004. [Practical] Glossary

**Question.** Give a production failure that the term 'grain' helps you describe, and the control you would add.

**Answer.** 'grain' matters because The key at which a row or a check is unique, such as as-of date plus trade_id. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'grain' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0005. [Foundation] Glossary

**Question.** What does 'population' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The rows that should be compared after the documented filters. In a sentence: I would name 'population' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'population' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'population'?

## Q0006. [Practical] Glossary

**Question.** Give a production failure that the term 'population' helps you describe, and the control you would add.

**Answer.** 'population' matters because The rows that should be compared after the documented filters. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'population' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0007. [Foundation] Glossary

**Question.** What does 'control total' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** An independent count or sum used to detect loss or duplication. In a sentence: I would name 'control total' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'control total' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'control total'?

## Q0008. [Practical] Glossary

**Question.** Give a production failure that the term 'control total' helps you describe, and the control you would add.

**Answer.** 'control total' matters because An independent count or sum used to detect loss or duplication. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'control total' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0009. [Foundation] Glossary

**Question.** What does 'break' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A difference that is not yet explained by a specified filter, reject, or ticketed adjustment. In a sentence: I would name 'break' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'break' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'break'?

## Q0010. [Practical] Glossary

**Question.** Give a production failure that the term 'break' helps you describe, and the control you would add.

**Answer.** 'break' matters because A difference that is not yet explained by a specified filter, reject, or ticketed adjustment. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'break' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0011. [Foundation] Glossary

**Question.** What does 'tolerance' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The maximum absolute amount difference allowed on a matched key. In a sentence: I would name 'tolerance' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'tolerance' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'tolerance'?

## Q0012. [Practical] Glossary

**Question.** Give a production failure that the term 'tolerance' helps you describe, and the control you would add.

**Answer.** 'tolerance' matters because The maximum absolute amount difference allowed on a matched key. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'tolerance' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0013. [Foundation] Glossary

**Question.** What does 'fail closed' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Do not publish the official output when the control cannot prove the data is good. In a sentence: I would name 'fail closed' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'fail closed' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'fail closed'?

## Q0014. [Practical] Glossary

**Question.** Give a production failure that the term 'fail closed' helps you describe, and the control you would add.

**Answer.** 'fail closed' matters because Do not publish the official output when the control cannot prove the data is good. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'fail closed' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0015. [Foundation] Glossary

**Question.** What does 'idempotent' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Running the same load again leaves a single correct copy. In a sentence: I would name 'idempotent' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'idempotent' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'idempotent'?

## Q0016. [Practical] Glossary

**Question.** Give a production failure that the term 'idempotent' helps you describe, and the control you would add.

**Answer.** 'idempotent' matters because Running the same load again leaves a single correct copy. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'idempotent' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0017. [Foundation] Glossary

**Question.** What does 'watermark' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The marker of what incremental data has already been processed successfully. In a sentence: I would name 'watermark' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'watermark' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'watermark'?

## Q0018. [Practical] Glossary

**Question.** Give a production failure that the term 'watermark' helps you describe, and the control you would add.

**Answer.** 'watermark' matters because The marker of what incremental data has already been processed successfully. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'watermark' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0019. [Foundation] Glossary

**Question.** What does 'reject' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A row kept out of the accepted population with a reason, and still counted. In a sentence: I would name 'reject' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'reject' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'reject'?

## Q0020. [Practical] Glossary

**Question.** Give a production failure that the term 'reject' helps you describe, and the control you would add.

**Answer.** 'reject' matters because A row kept out of the accepted population with a reason, and still counted. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'reject' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0021. [Foundation] Glossary

**Question.** What does 'staging' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A landing table that still resembles the file, before business transforms. In a sentence: I would name 'staging' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'staging' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'staging'?

## Q0022. [Practical] Glossary

**Question.** Give a production failure that the term 'staging' helps you describe, and the control you would add.

**Answer.** 'staging' matters because A landing table that still resembles the file, before business transforms. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'staging' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0023. [Foundation] Glossary

**Question.** What does 'lineage' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The recorded path a number took from source to report. In a sentence: I would name 'lineage' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'lineage' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'lineage'?

## Q0024. [Practical] Glossary

**Question.** Give a production failure that the term 'lineage' helps you describe, and the control you would add.

**Answer.** 'lineage' matters because The recorded path a number took from source to report. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'lineage' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0025. [Foundation] Glossary

**Question.** What does 'schema drift' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** An unagreed change to names, order, or types. In a sentence: I would name 'schema drift' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'schema drift' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'schema drift'?

## Q0026. [Practical] Glossary

**Question.** Give a production failure that the term 'schema drift' helps you describe, and the control you would add.

**Answer.** 'schema drift' matters because An unagreed change to names, order, or types. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'schema drift' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0027. [Foundation] Glossary

**Question.** What does 'referential integrity' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A code on the fact row exists on the reference row effective that day. In a sentence: I would name 'referential integrity' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'referential integrity' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'referential integrity'?

## Q0028. [Practical] Glossary

**Question.** Give a production failure that the term 'referential integrity' helps you describe, and the control you would add.

**Answer.** 'referential integrity' matters because A code on the fact row exists on the reference row effective that day. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'referential integrity' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0029. [Foundation] Glossary

**Question.** What does 'reasonableness' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A plausibility check against history, used after reconciliation, not instead of it. In a sentence: I would name 'reasonableness' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'reasonableness' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'reasonableness'?

## Q0030. [Practical] Glossary

**Question.** Give a production failure that the term 'reasonableness' helps you describe, and the control you would add.

**Answer.** 'reasonableness' matters because A plausibility check against history, used after reconciliation, not instead of it. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'reasonableness' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0031. [Foundation] Glossary

**Question.** What does 'run_id' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A unique id for one execution so logs and evidence can be tied together. In a sentence: I would name 'run_id' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'run_id' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'run_id'?

## Q0032. [Practical] Glossary

**Question.** Give a production failure that the term 'run_id' helps you describe, and the control you would add.

**Answer.** 'run_id' matters because A unique id for one execution so logs and evidence can be tied together. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'run_id' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0033. [Foundation] Glossary

**Question.** What does 'official run' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A run whose output may be consumed as the risk number of record. In a sentence: I would name 'official run' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'official run' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'official run'?

## Q0034. [Practical] Glossary

**Question.** Give a production failure that the term 'official run' helps you describe, and the control you would add.

**Answer.** 'official run' matters because A run whose output may be consumed as the risk number of record. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'official run' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0035. [Foundation] Glossary

**Question.** What does 'indicative run' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A preview that must be labeled and must not be stored as official. In a sentence: I would name 'indicative run' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'indicative run' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'indicative run'?

## Q0036. [Practical] Glossary

**Question.** Give a production failure that the term 'indicative run' helps you describe, and the control you would add.

**Answer.** 'indicative run' matters because A preview that must be labeled and must not be stored as official. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'indicative run' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0037. [Foundation] Glossary

**Question.** What does 'delta feed' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A file of changes, not the full population. In a sentence: I would name 'delta feed' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'delta feed' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'delta feed'?

## Q0038. [Practical] Glossary

**Question.** Give a production failure that the term 'delta feed' helps you describe, and the control you would add.

**Answer.** 'delta feed' matters because A file of changes, not the full population. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'delta feed' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0039. [Foundation] Glossary

**Question.** What does 'snapshot feed' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A file of the full population for one as-of date. In a sentence: I would name 'snapshot feed' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'snapshot feed' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'snapshot feed'?

## Q0040. [Practical] Glossary

**Question.** Give a production failure that the term 'snapshot feed' helps you describe, and the control you would add.

**Answer.** 'snapshot feed' matters because A file of the full population for one as-of date. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'snapshot feed' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0041. [Foundation] Glossary

**Question.** What does 'SCD2' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A history pattern that closes the old reference row and inserts a new version. In a sentence: I would name 'SCD2' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'SCD2' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'SCD2'?

## Q0042. [Practical] Glossary

**Question.** Give a production failure that the term 'SCD2' helps you describe, and the control you would add.

**Answer.** 'SCD2' matters because A history pattern that closes the old reference row and inserts a new version. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'SCD2' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0043. [Foundation] Glossary

**Question.** What does 'CDC' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Change data capture: inserts, updates, and deletes from a source log. In a sentence: I would name 'CDC' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'CDC' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'CDC'?

## Q0044. [Practical] Glossary

**Question.** Give a production failure that the term 'CDC' helps you describe, and the control you would add.

**Answer.** 'CDC' matters because Change data capture: inserts, updates, and deletes from a source log. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'CDC' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0045. [Foundation] Glossary

**Question.** What does 'shadow partition' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A hidden copy you load and check before consumers can read it. In a sentence: I would name 'shadow partition' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'shadow partition' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'shadow partition'?

## Q0046. [Practical] Glossary

**Question.** Give a production failure that the term 'shadow partition' helps you describe, and the control you would add.

**Answer.** 'shadow partition' matters because A hidden copy you load and check before consumers can read it. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'shadow partition' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0047. [Foundation] Glossary

**Question.** What does 'done marker' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A signal written after a file is complete so the consumer does not read a partial file. In a sentence: I would name 'done marker' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'done marker' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'done marker'?

## Q0048. [Practical] Glossary

**Question.** Give a production failure that the term 'done marker' helps you describe, and the control you would add.

**Answer.** 'done marker' matters because A signal written after a file is complete so the consumer does not read a partial file. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'done marker' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0049. [Foundation] Glossary

**Question.** What does 'business key' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The real-world identifier, as opposed to a database surrogate key. In a sentence: I would name 'business key' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'business key' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'business key'?

## Q0050. [Practical] Glossary

**Question.** Give a production failure that the term 'business key' helps you describe, and the control you would add.

**Answer.** 'business key' matters because The real-world identifier, as opposed to a database surrogate key. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'business key' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0051. [Foundation] Glossary

**Question.** What does 'surrogate key' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A technical identifier generated by a database. It is not the reconcile key. In a sentence: I would name 'surrogate key' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'surrogate key' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'surrogate key'?

## Q0052. [Practical] Glossary

**Question.** Give a production failure that the term 'surrogate key' helps you describe, and the control you would add.

**Answer.** 'surrogate key' matters because A technical identifier generated by a database. It is not the reconcile key. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'surrogate key' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0053. [Foundation] Glossary

**Question.** What does 'fan-out' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A join that multiplies rows because the key is not unique on one side. In a sentence: I would name 'fan-out' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'fan-out' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'fan-out'?

## Q0054. [Practical] Glossary

**Question.** Give a production failure that the term 'fan-out' helps you describe, and the control you would add.

**Answer.** 'fan-out' matters because A join that multiplies rows because the key is not unique on one side. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'fan-out' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0055. [Foundation] Glossary

**Question.** What does 'anti-join' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A query that returns rows on one side with no match on the other. In a sentence: I would name 'anti-join' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'anti-join' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'anti-join'?

## Q0056. [Practical] Glossary

**Question.** Give a production failure that the term 'anti-join' helps you describe, and the control you would add.

**Answer.** 'anti-join' matters because A query that returns rows on one side with no match on the other. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'anti-join' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0057. [Foundation] Glossary

**Question.** What does 'materiality' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The business importance of a difference. It prioritizes work. It does not excuse a missing official key. In a sentence: I would name 'materiality' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'materiality' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'materiality'?

## Q0058. [Practical] Glossary

**Question.** Give a production failure that the term 'materiality' helps you describe, and the control you would add.

**Answer.** 'materiality' matters because The business importance of a difference. It prioritizes work. It does not excuse a missing official key. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'materiality' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0059. [Foundation] Glossary

**Question.** What does 'quarantine' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Holding bad rows aside with a reason instead of mixing them into the published set. In a sentence: I would name 'quarantine' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'quarantine' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'quarantine'?

## Q0060. [Practical] Glossary

**Question.** Give a production failure that the term 'quarantine' helps you describe, and the control you would add.

**Answer.** 'quarantine' matters because Holding bad rows aside with a reason instead of mixing them into the published set. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'quarantine' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0061. [Foundation] Glossary

**Question.** What does 'data contract' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The versioned agreement about a feed's layout, grain, and failure behavior. In a sentence: I would name 'data contract' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'data contract' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'data contract'?

## Q0062. [Practical] Glossary

**Question.** Give a production failure that the term 'data contract' helps you describe, and the control you would add.

**Answer.** 'data contract' matters because The versioned agreement about a feed's layout, grain, and failure behavior. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'data contract' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0063. [Foundation] Glossary

**Question.** What does 'exit code' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The numeric status the scheduler reads. Zero is success. In a sentence: I would name 'exit code' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'exit code' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'exit code'?

## Q0064. [Practical] Glossary

**Question.** Give a production failure that the term 'exit code' helps you describe, and the control you would add.

**Answer.** 'exit code' matters because The numeric status the scheduler reads. Zero is success. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'exit code' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0065. [Foundation] Glossary

**Question.** What does 'pinned dependency' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A fixed library version you tested, so production does not drift. In a sentence: I would name 'pinned dependency' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'pinned dependency' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'pinned dependency'?

## Q0066. [Practical] Glossary

**Question.** Give a production failure that the term 'pinned dependency' helps you describe, and the control you would add.

**Answer.** 'pinned dependency' matters because A fixed library version you tested, so production does not drift. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'pinned dependency' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0067. [Foundation] Glossary

**Question.** What does 'backfill' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A rerun for a past business date using that date's inputs and reference data. In a sentence: I would name 'backfill' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'backfill' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'backfill'?

## Q0068. [Practical] Glossary

**Question.** Give a production failure that the term 'backfill' helps you describe, and the control you would add.

**Answer.** 'backfill' matters because A rerun for a past business date using that date's inputs and reference data. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'backfill' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0069. [Foundation] Glossary

**Question.** What does 'P&L' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Profit and loss over a period. It is not notional. In a sentence: I would name 'P&L' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'P&L' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'P&L'?

## Q0070. [Practical] Glossary

**Question.** Give a production failure that the term 'P&L' helps you describe, and the control you would add.

**Answer.** 'P&L' matters because Profit and loss over a period. It is not notional. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'P&L' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0071. [Foundation] Glossary

**Question.** What does 'notional' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A face or contractual amount used to scale a position. In a sentence: I would name 'notional' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'notional' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'notional'?

## Q0072. [Practical] Glossary

**Question.** Give a production failure that the term 'notional' helps you describe, and the control you would add.

**Answer.** 'notional' matters because A face or contractual amount used to scale a position. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'notional' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0073. [Foundation] Glossary

**Question.** What does 'market value' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The current worth of a position. In a sentence: I would name 'market value' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'market value' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'market value'?

## Q0074. [Practical] Glossary

**Question.** Give a production failure that the term 'market value' helps you describe, and the control you would add.

**Answer.** 'market value' matters because The current worth of a position. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'market value' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0075. [Foundation] Glossary

**Question.** What does 'VaR' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A model estimate of potential loss at a stated confidence and horizon. In a sentence: I would name 'VaR' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'VaR' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'VaR'?

## Q0076. [Practical] Glossary

**Question.** Give a production failure that the term 'VaR' helps you describe, and the control you would add.

**Answer.** 'VaR' matters because A model estimate of potential loss at a stated confidence and horizon. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'VaR' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0077. [Foundation] Glossary

**Question.** What does 'risk factor' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A market item that can move value, such as a price or a curve. In a sentence: I would name 'risk factor' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'risk factor' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'risk factor'?

## Q0078. [Practical] Glossary

**Question.** Give a production failure that the term 'risk factor' helps you describe, and the control you would add.

**Answer.** 'risk factor' matters because A market item that can move value, such as a price or a curve. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'risk factor' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0079. [Foundation] Glossary

**Question.** What does 'sensitivity' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** How value changes when one risk factor moves by a defined amount. In a sentence: I would name 'sensitivity' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'sensitivity' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'sensitivity'?

## Q0080. [Practical] Glossary

**Question.** Give a production failure that the term 'sensitivity' helps you describe, and the control you would add.

**Answer.** 'sensitivity' matters because How value changes when one risk factor moves by a defined amount. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'sensitivity' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0081. [Foundation] Glossary

**Question.** What does 'FRTB' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The market-risk capital framework. Data controls focus on complete, traceable, in-scope inputs. In a sentence: I would name 'FRTB' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'FRTB' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'FRTB'?

## Q0082. [Practical] Glossary

**Question.** Give a production failure that the term 'FRTB' helps you describe, and the control you would add.

**Answer.** 'FRTB' matters because The market-risk capital framework. Data controls focus on complete, traceable, in-scope inputs. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'FRTB' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0083. [Foundation] Glossary

**Question.** What does 'historical VaR' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** VaR from applying past market moves to today's official book. In a sentence: I would name 'historical VaR' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'historical VaR' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'historical VaR'?

## Q0084. [Practical] Glossary

**Question.** Give a production failure that the term 'historical VaR' helps you describe, and the control you would add.

**Answer.** 'historical VaR' matters because VaR from applying past market moves to today's official book. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'historical VaR' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0085. [Foundation] Glossary

**Question.** What does 'parametric VaR' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** VaR from a variance-covariance style model using sensitivities and correlations. In a sentence: I would name 'parametric VaR' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'parametric VaR' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'parametric VaR'?

## Q0086. [Practical] Glossary

**Question.** Give a production failure that the term 'parametric VaR' helps you describe, and the control you would add.

**Answer.** 'parametric VaR' matters because VaR from a variance-covariance style model using sensitivities and correlations. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'parametric VaR' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0087. [Foundation] Glossary

**Question.** What does 'Monte Carlo VaR' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** VaR from many simulated market paths applied to the official book. In a sentence: I would name 'Monte Carlo VaR' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'Monte Carlo VaR' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'Monte Carlo VaR'?

## Q0088. [Practical] Glossary

**Question.** Give a production failure that the term 'Monte Carlo VaR' helps you describe, and the control you would add.

**Answer.** 'Monte Carlo VaR' matters because VaR from many simulated market paths applied to the official book. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'Monte Carlo VaR' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0089. [Foundation] Glossary

**Question.** What does 'backtesting' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Comparing a risk estimate with subsequent P&L. In a sentence: I would name 'backtesting' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'backtesting' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'backtesting'?

## Q0090. [Practical] Glossary

**Question.** Give a production failure that the term 'backtesting' helps you describe, and the control you would add.

**Answer.** 'backtesting' matters because Comparing a risk estimate with subsequent P&L. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'backtesting' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0091. [Foundation] Glossary

**Question.** What does 'COB' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Close of business, the as-of snapshot for that market day. In a sentence: I would name 'COB' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'COB' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'COB'?

## Q0092. [Practical] Glossary

**Question.** Give a production failure that the term 'COB' helps you describe, and the control you would add.

**Answer.** 'COB' matters because Close of business, the as-of snapshot for that market day. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'COB' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0093. [Foundation] Glossary

**Question.** What does 'FX rate' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** The approved conversion rate for a currency pair on a business date. In a sentence: I would name 'FX rate' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'FX rate' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'FX rate'?

## Q0094. [Practical] Glossary

**Question.** Give a production failure that the term 'FX rate' helps you describe, and the control you would add.

**Answer.** 'FX rate' matters because The approved conversion rate for a currency pair on a business date. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'FX rate' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0095. [Foundation] Glossary

**Question.** What does 'sign convention' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** Which direction is positive. Absolute sums can hide a flipped sign. In a sentence: I would name 'sign convention' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'sign convention' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'sign convention'?

## Q0096. [Practical] Glossary

**Question.** Give a production failure that the term 'sign convention' helps you describe, and the control you would add.

**Answer.** 'sign convention' matters because Which direction is positive. Absolute sums can hide a flipped sign. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'sign convention' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0097. [Foundation] Glossary

**Question.** What does 'encoding' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** How bytes become characters. The contract must name it. In a sentence: I would name 'encoding' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'encoding' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'encoding'?

## Q0098. [Practical] Glossary

**Question.** Give a production failure that the term 'encoding' helps you describe, and the control you would add.

**Answer.** 'encoding' matters because How bytes become characters. The contract must name it. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'encoding' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?

## Q0099. [Foundation] Glossary

**Question.** What does 'BOM' mean in a data-quality automation interview, and how would you use it in a sentence about a trade batch?

**Answer.** A byte-order mark that can stick to the first column name in a UTF-8 file. In a sentence: I would name 'BOM' explicitly while reconciling the trade file to the risk position, and I would attach a check, a severity, or an investigation step to it rather than leaving it as a definition.

**Real example.** Example: on as-of 2026-03-13 I use 'BOM' while explaining a 4-row, 1200.00 gap between the trade header and the risk mart.

**Follow-up.** What is a common way candidates misuse the term 'BOM'?

## Q0100. [Practical] Glossary

**Question.** Give a production failure that the term 'BOM' helps you describe, and the control you would add.

**Answer.** 'BOM' matters because A byte-order mark that can stick to the first column name in a UTF-8 file. A failure I would describe with this term is a published risk number that cannot be traced or reproduced for one as-of date. The control is to record the term in the contract or the evidence: store it, test it, and fail the official run when it is violated. I would add a fixture so the failure returns as a red test instead of a night-time surprise.

**Real example.** Ticket text: 'BOM' violated on 2026-03-13. Evidence shows the expected and actual values. The official publish is blocked until the control passes.

**Follow-up.** Would that control fail closed or warn on an indicative run?
