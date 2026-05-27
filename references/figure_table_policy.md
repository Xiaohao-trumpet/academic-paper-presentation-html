# Figure And Table Policy

The generated HTML briefing should show the paper's evidence, not just describe it.

## Must Extract

- Main architecture or pipeline figure.
- Data construction or preprocessing figure when important.
- Any figure/table tied to a named RQ.
- Main results table.
- Retrieval/model/baseline comparison tables.
- Ablation tables.
- Efficiency/sensitivity plots if they support a discussion.
- Case study figure if present.

## Optional

- Background examples if they clarify the task.
- Algorithm boxes if the method is hard to explain in prose.
- Additional appendix tables only if the user requests exhaustive coverage.

## Cropping Guidelines

- Crop tightly enough that table text is readable.
- Include table/figure title when useful.
- Avoid capturing unrelated columns from the PDF page.
- Use descriptive lowercase filenames.
- Keep temporary full-page renders out of final HTML.

## Caption Guidelines

Every asset needs a Chinese caption:

```text
论文表 2：不同 backbone LLM 下，RLCoder 相比 RawRAG 和 RepoCoder 的性能对比。
```

Captions should explain what the figure/table proves, not just repeat its title.

## Evidence Mapping

Create this mental mapping before writing:

```text
RQ1 -> main result table + training curve
RQ2 -> retriever comparison table
RQ3 -> ablation table + extra stop-signal table
RQ4 -> generalization/integration table
Case Study -> qualitative figure
```

If a paper uses different RQs, adapt the mapping but preserve complete coverage.
