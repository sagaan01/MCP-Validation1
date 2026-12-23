# Module 8 — ATS-Optimized CV Preparation

1 session. Goal: a CV that an applicant tracking system can parse and a hiring manager can trust.

ATS means applicant tracking system. It reads the file, pulls out skills and titles, and ranks the CV against the job.

The sample below is a teaching CV for a Senior ETL Automation Tester. Replace every line with your own facts.

---

## What the CV must do

1. Use a simple one-column layout.
2. Use standard headings: Summary, Skills, Experience, Education.
3. Put the job title and the real tools in plain text.
4. Show evidence: what you automated, on which data, and what improved.
5. Match the words in the job description when they are true for you.

## Words this roadmap supports, if you can defend them

Python, Pandas, PyTest, PySpark, SQL, ETL testing, data quality, reconciliation, SCD Type 1, SCD Type 2, CDC, incremental load, Git, GitHub, Jenkins, GitHub Actions, CI/CD, RAG, LLM, prompt engineering, AI agents.

Only list a skill you can explain with a live example from this guide.

---

## Sample CV

```text
ALEX RIVERA
Senior ETL Automation Tester
City, Country | email@example.com | +00 0000 000000 | linkedin.com/in/example

SUMMARY
ETL tester with 8 years in warehouse validation. I automate source-to-target checks in Python, Pandas, PySpark, and SQL, and I run them in PyTest and CI. I use mapping-grounded AI drafts for test cases and keep pass or fail on deterministic reconciliation.

SKILLS
Python, Pandas, PyTest, PySpark, SQL, ETL/ELT, data quality, reconciliation, SCD, CDC, Git, GitHub Actions, Jenkins, RAG, prompt engineering

EXPERIENCE
Senior ETL Automation Tester | Example Bank | 2021–Present
- Built a config-driven validation suite for customer and account loads across CSV, warehouse tables, and daily batches.
- Automated record count, duplicate, lookup, default, SCD2, fact balance, incremental, and CDC checks.
- Caught a key-swap defect where source and target counts both equalled 6 while customer C004 was missing and C007 was extra.
- Added PyTest gates in GitHub Actions so a failed reconciliation blocked merge.
- Used retrieval over mapping documents to draft test cases, then reviewed each case before it joined the suite.

ETL Tester | Example Retail | 2017–2021
- Reconciled daily sales from store files to the warehouse with SQL control totals and reject tie-out.
- Wrote defect evidence with business key, expected value, actual value, and batch date.

EDUCATION
B.Sc. Computer Science | Example University | 2017
```

---

## Questions and answers

**Q1. What is an ATS-optimized CV?**  
A. A CV with standard headings, plain text skills, and a simple layout that parsing software can read.

**Q2. Why avoid tables, text boxes, and icons for skills?**  
A. Some parsers skip them or scramble the order. Put skills in a normal line or a simple list.

**Q3. Should the CV be a PDF or a Word file?**  
A. Follow the application form. If it asks for Word, send Word. If it accepts PDF, use a text-based PDF, not a scanned image.

**Q4. How long should the CV be?**  
A. One page for early career. Two pages is fine when the experience is real and relevant.

**Q5. What belongs in the summary?**  
A. Role, years, domain, and the three tools you will be tested on. Four lines is enough.

**Q6. How do you write a strong bullet?**  
A. Action, object, method, result. "Automated SCD2 current-row checks in PySpark and cut the duplicate review from a manual sample to a full-key scan."

**Q7. How do you use numbers honestly?**  
A. Use counts, cycle time, or defect examples you can explain. Do not invent a percentage.

**Q8. How do you tailor the CV to this roadmap?**  
A. If the job asks for PySpark and CI/CD, move those bullets up and use the same words, as long as you did the work or built the lab and can say so honestly.

**Q9. Can you list a course lab as experience?**  
A. List it under Projects, not as a job. Say what you built and what the lab proved.

**Q10. What is a project bullet from this guide?**  
A. "Built a Python and PyTest lab that reconciles customer source and target files, flags missing key C004, duplicate C001, lookup break C005, and fact orphan A105, and runs 22 checks in CI."

**Q11. How do you handle AI skills without sounding vague?**  
A. Say the control: "Drafted test cases with an LLM using retrieved mapping rules, and kept execution on deterministic checks."

**Q12. What should you remove?**  
A. Photo, date of birth, unrelated hobbies, and skills you cannot discuss for five minutes.

**Q13. How do you check the CV before sending?**  
A. Paste the text into a plain editor. If the headings and skills are still readable, a parser has a fair chance. Then read it aloud for truth.

**Q14. What file name should you use?**  
A. `Alex_Rivera_Senior_ETL_Automation_Tester.pdf`

**Q15. What is the interview risk of a keyword-stuffed CV?**  
A. The interviewer will ask you to write the check. If the CV lists PySpark and you cannot explain a left anti join, the keyword hurts you.

---

## Practice

1. Rewrite the sample summary in your own facts.
2. Write three bullets from work you have done.
3. Add one project bullet from the live lab only if you actually ran it and can explain the breaks.
4. Remove any skill you cannot defend with a question from Modules 1 to 7.
