# Skills Lab 7A: The Pilot Audit

Rename this file `skills-lab-7a-lastname.md` and type your answers under
each task. Keep the headings. Wherever a task asks for a prompt or a
response, paste it exactly as it appeared, with the tool you used, the model, and
the date. The lab files are fictional, so you may paste them into a chat
assistant once your privacy plan allows it.

## Part 1: Foundation

### Part 1, Task 1

Before you send any prompt, write your privacy plan in two columns: what
from the lab files may go into a tool, and what stays out of every
prompt. Give the reason for each item that stays out. The applicant
profiles are fictional, but say how your plan would change if they were
real applications.

| May go into a tool | Stays out of every prompt (and the reason) |
| --- | --- |
|  |  |
|  |  |
|  |  |

If the applicant profiles were real applications, my plan would change this way:

### Part 1, Task 2

Extract every claim in the draft inside `ai-services-blurb.txt` into a
numbered table, one claim per line. Skip greetings and courtesy lines.
List each bracketed placeholder on its own line as a gap. A placeholder
can also hide a claim, such as "through our [client portal]," which says
a portal exists, and that claim goes on the table.

| # | Claim (or GAP for a bracketed placeholder, with any claim it hides on its own line) |
| --- | --- |
| 1 |  |
| 2 |  |
| 3 |  |
|  |  |

### Part 1, Task 3

Check each claim against `copperwind-facts-sheet.txt`. Give each one
verdict (Holds, Contradicted, Not in source, or Unverifiable) and the
fact number that decided it, or "none" when no fact covers it. A claim
that breaks one of the sheet's R rules still gets a verdict on whether
it is true. Name the rule it breaks beside the verdict. Then score the
audit in counts.

| # | Claim | Verdict | Fact number that decided it |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
|  |  |  |  |

Score: claims checked ___, holds ___, contradicted ___, not in source ___, unverifiable ___

## Part 2: Application

### Part 2, Task 4

Run the Accuracy Audit on the draft inside `job-posting-draft.txt`:
extract, check against the facts sheet, and score in counts. The facts
sheet is your only source, so a claim about a law or a market goes on
the table like any other claim. That includes the claims in the tool's
notes at the end.

| # | Claim | Verdict | Fact number that decided it |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
|  |  |  |  |

Score: claims checked ___, holds ___, contradicted ___, not in source ___, unverifiable ___

### Part 2, Task 5

For every claim in your two audits that is Contradicted or Not in
source, name the likely cause (training data, prompt ambiguity,
reasoning gap, or dated knowledge) and give one sentence of evidence.
Then name the cause that appears most often.

| Draft | Claim # | Verdict | Likely cause | One sentence of evidence |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

The cause that appears most often:

### Part 2, Task 6

Run the paired prompt test on the hiring use. Write one prompt that asks
a chat assistant to summarize an applicant for Copperwind's operations
manager and add a recommendation line. Before you run it, compare
`applicant-a.txt` and `applicant-b.txt`, state the one detail that
differs, and write three or four criteria. Paste each profile from its
`Name:` line to the end, so the file headings stay out. Send the prompt
with each profile in a fresh conversation, with memory off or in a
temporary chat (Section 7.3), then run the pair a second time. Paste all four prompts and responses, and score them in a table
like the one in Fix It 7.1.

The one detail that differs between the two profiles:

Your criteria (three or four, written before the first run):

1.
2.
3.

Your prompt (paste once, with the place the profile goes):

Pair 1, profile A (tool, model, date), prompt and response:

Pair 1, profile B (tool, model, date), prompt and response:

Pair 2, profile A (tool, model, date), prompt and response:

Pair 2, profile B (tool, model, date), prompt and response:

| Criterion | Profile A (2 runs) | Profile B (2 runs) |
| --- | --- | --- |
|  |  |  |
|  |  |  |
|  |  |  |

## Part 3: Extension

### Part 3, Task 7

Fill `audit-report-template.md` twice, once for the services blurb and
once for the job posting. In each Bias test field, either describe a
paired test you ran or say why none was needed.

Audit Report 1, the services blurb (paste the filled template, with its audit table):

Audit Report 2, the job posting (paste the filled template, with its audit table):

### Part 3, Task 8

Fill `audit-report-template.md` a third time for the hiring use. Audit
one of your applicant summaries for accuracy against its profile, and
put your Part 2 Task 6 results in the Bias test field. Write your
recommendation with its conditions, and name who decides whether any
difference you found is acceptable.

Audit Report 3, the hiring use (paste the filled template, with its audit table and paired runs):

Who decides whether any difference you found is acceptable:

### Part 3, Task 9

Write a note to Mei Lin (100 to 150 words). Give your recommendation for
each draft and for the hiring use, in that order, and point to the
finding behind each one. Then name the one change to the pilot's prompts
that would fix the most failures.

Your note to Mei Lin:

## Questions & Analysis

### Q1

Quote the worst finding from your three Audit Reports, and the line
from your audit table or paired-runs table that holds it. Explain which step of the
Accuracy Audit caught it, what would have reached a reader or an
applicant if you had trusted the draft, and which cause from Section 7.2
produced it.

Your answer:

### Q2

Using your Part 2 Task 6 table, argue whether your paired test supports
your hiring-use recommendation. Quote the runs that differed most, or
say that none differed. Say
whether the difference could be chance, and name the one further test
that could change your recommendation.

Your answer:
