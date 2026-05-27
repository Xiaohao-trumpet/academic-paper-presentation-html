---
name: paper-to-html-briefing
description: Convert an academic paper PDF into a polished Chinese HTML briefing section for interviews, group meetings, or personal academic websites. Use when the user provides a paper PDF and wants a presentation-ready HTML explanation with background, related work, motivation, methodology, equations, experiments, RQs, tables, figures, and result analysis.
metadata:
  short-description: Paper PDF to Chinese HTML briefing
---

# Paper To HTML Briefing

This skill turns an academic paper PDF into a presentation-ready HTML `paper-card` section. It is not a generic summary skill. The goal is a page section that can be read aloud in an interview or group meeting, with enough detail to explain the paper's motivation, method, formulas, experiments, tables, figures, and conclusions.

## Output Target

Create or update an HTML section that follows the host page's existing design. Prefer reusing existing classes such as `card`, `paper-card`, `paper-section`, `paper-title`, `paper-venue`, `academic-list`, and `highlight`.

Default structure:

1. Paper metadata: venue/status, title, authors.
2. Problem background: task definition and why it matters.
3. Related work and limitations: baseline methods and concrete gaps.
4. Motivation: the paper's named problems or inferred pain points.
5. Methodology: complete method walkthrough, not a short summary.
6. Experimental setup: RQs, datasets, metrics, baselines, model/training details.
7. Experiments and results: every RQ with evidence, table/figure, key numbers, and analysis.
8. Case study or qualitative analysis if present.
9. Closing takeaway if the host page style benefits from it.

## Required Workflow

### 1. Inspect The Host Page

Before writing HTML:

- Locate an existing paper explanation section if one exists.
- Reuse its visual grammar: cards, captions, image frames, inline formulas, list style, icon style.
- Insert the new section at the user-requested position. If unspecified, put it after existing paper cards in the publications section.
- Do not redesign the entire page.

### 2. Extract The Paper Structure

Use `scripts/extract_pdf_text.py` and `scripts/inspect_pdf_structure.py` when available.

Identify:

- title, authors, venue/year if available
- abstract and introduction claims
- section headings and subsection headings
- methodology components
- formulas and named mechanisms
- experimental RQs
- datasets, baselines, metrics, training details
- figure captions, table captions, case studies
- conclusion claims

If text extraction is imperfect, inspect specific PDF pages with available PDF tools.

### 3. Build The Briefing Outline

Use the schema in `references/html_section_schema.md`.

For each major claim, write in this pattern:

- **What problem it addresses**
- **How it is designed**
- **Why it helps**
- **What evidence supports it**

For software engineering papers, experiments are first-class content. Do not compress the results into two bullets.

### 4. Extract Figures And Tables

Use `scripts/extract_pdf_assets.py` or equivalent PDF tools.

Default extraction policy:

- Keep the main framework/method figure.
- Keep data construction or algorithm figures if they explain the workflow.
- Keep every table/figure used to answer an RQ.
- Keep ablation tables.
- Keep case-study figures if present.
- For SE papers, prioritize tables because they often contain the core evidence.

Store assets under a paper-specific folder, for example:

```text
fig/<paper-slug>/
```

Use stable lowercase names:

```text
overview.png
method-pipeline.png
benchmark-stats.png
main-results.png
retrieval-results.png
ablation-results.png
case-study.png
```

### 5. Write Methodology Deeply

The methodology section must not be thin. It should follow the paper's own method structure. Include formulas when they are central.

Minimum method coverage:

- overview of the full pipeline
- input/output definitions
- data construction or preprocessing
- core model/mechanism
- reward/loss/objective if any
- special mechanisms introduced to solve specific limitations
- inference procedure

For formulas:

- Preserve the core formula in HTML-friendly form using `<sub>`, `<sup>`, `&Sigma;`, `&le;`, etc.
- Immediately explain variables in Chinese.
- Explain why the formula is used, not just what it is.

### 6. Write Experiments Rigorously

The experimental section must be organized by RQ when the paper has RQs.

For each RQ include:

- **实验形式**: what is compared and under what setting
- **表格/图**: include the table/figure image and caption
- **主要现象**: key numbers and trends
- **结果分析**: why this supports the claim
- **面试讲法**: if useful, one sentence explaining how to present the takeaway

Do not omit tables because they look dense. Dense tables are acceptable in this briefing format when they are the paper's evidence.

### 7. Validate

Before final response:

- Run `scripts/validate_html_assets.py` or equivalent check.
- Confirm every local `<img src="./...">` exists.
- Confirm temporary extraction images are not referenced.
- Confirm the inserted section is inside the intended parent section.
- If a dev server is not needed, tell the user the HTML file can be opened directly.

## Reference Files

- `references/html_section_schema.md`: canonical HTML card structure and content slots.
- `references/se_paper_analysis_rubric.md`: how to analyze software engineering papers.
- `references/figure_table_policy.md`: which figures/tables to extract and how to caption them.

## Scripts

- `scripts/extract_pdf_text.py`: extract full or page-ranged text from a PDF.
- `scripts/inspect_pdf_structure.py`: find likely sections, RQs, figures, and tables.
- `scripts/extract_pdf_assets.py`: crop PDF pages into PNG assets with `pdftoppm`.
- `scripts/validate_html_assets.py`: check local image references in HTML.

## Style Rules

- Default output language is Chinese unless the user asks otherwise.
- Use concise but explanatory Chinese. The reader should be able to speak from the page.
- Prefer concrete nouns and paper-specific terms over generic summary language.
- Every figure/table needs a caption explaining what it proves.
- Preserve the host page's CSS and inline image frame style.
- Avoid marketing layout, hero sections, decorative backgrounds, or unrelated UI changes.
