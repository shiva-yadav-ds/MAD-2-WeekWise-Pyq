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

## Topic filter and question analysis

The reader has a "Questions" menu. *Exam order* shows the weekly PDF as it is. *Topic-wise* shows the same questions grouped by topic, and one topic can be picked. *Question Analysis* (under Week-12 in the sidebar) counts the questions by week and topic. Direct links: `index.html?week=6&view=topics&topic=nested-routes` and `index.html?view=analysis&week=6`.

`source/topics.json` holds the topic list and, for every question, a stable id (its paper and question number), one main topic and optional further topics (`also`). A question is matched by a fingerprint of its text. Some questions share a program or a scenario, which the weekly PDF prints inside the first of them: `sharesUntil` of that question says where the shared part ends, and the others name it in `sharedFrom`. Each has its own topic and is counted once. Under a topic without the first question, the shared part is printed again, once and complete, directly above.

Topics stand in learning order, not by count or name: what a topic builds on comes before it. `learningOrder` of a topic gives its place in each week, and the check stops when a week is not numbered 1, 2, 3, …. The topic menu, *All Topics* and the count tables of the analysis follow it; the charts there rank by count.

Nearly all code in the weekly PDFs is pictures, so the topic-wise pages are stored without them. A `.tail` file in `output/pdf/topics/` holds the pages in topic order and uses the pictures inside the weekly PDF. The reader joins the two, also for *Download*. Whenever a weekly PDF changes, build the topics again.

After changing a question or a topic, run:

```sh
python3 scripts/build-topics.py --check   # every question has its topic?
python3 scripts/build-topics.py           # build (needs xelatex, poppler and the Python package pypdf)
```

The LaTeX source is not in this repository because its pictures are as large as the PDFs; `MAD2_SOURCE` names the folder that has it (default `../.mad2-audit`). A new or edited question makes the check stop and print its week, exam and fingerprint: add or update its entry in `source/topics.json`. The build writes `output/pdf/topics/` and `data/topics.json`, which both the filter and the analysis read, so no count is stored anywhere else. The weekly PDFs are never changed.

## Shared design

`styles.css`, `analysis.css`, `analysis.js`, `site.js`, `theme.js`, `moved.js` and `scripts/portal_page.py` are the same in all nine week-wise portals and follow the design of IITM Scholar Hub. Copy a change in one of them to the other portals. Scholar Hub also serves this portal at `/notes/`; this address keeps working.
