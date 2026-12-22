# IITM APP DEV-2 Week Wise Questions

An unofficial, student-created question portal for Modern Application Development-2 (IIT Madras BS). It has question PDFs with answer keys for Weeks 1–12, a scratch-to-reveal PDF reader and a topic page for each week.

Live site: https://shiva-yadav-ds.github.io/MAD-2-WeekWise-Pyq/

## Content

- 1,054 questions from 52 official papers (quizzes and end-term exams, 2022 to 2026), each placed in its syllabus week.
- Newest exam first inside every week; original question numbers are kept.
- A question repeated across papers is kept once. `Application_Development_2_weekwise_question_mapping.md` lists the week rules, source papers, repeats left out and the notes printed in the PDFs.

## Files

- `output/pdf/Application_Development_2_week_N_QP.pdf`: the week PDFs.
- `scratch.html`: the PDF reader; every answer stays covered until it is scratched.
- `seo-config.json`: week topics, counts and descriptions.

After a change, run:

```sh
python3 scripts/check-site.py
node scripts/test-viewer.cjs
```

## Local preview

```sh
python3 -m http.server 8000
```

Curated by Shiva (25f1000035). Not affiliated with IIT Madras.
