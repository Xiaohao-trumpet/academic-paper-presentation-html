# Software Engineering Paper Analysis Rubric

For software engineering papers, prioritize empirical rigor. The briefing should make the paper's evidence chain visible.

## Background

Answer:

- What SE task is being studied?
- What is the realistic setting?
- Why do existing ML/LLM approaches struggle?
- What failure mode does the paper care about?

## Related Work

Do not merely list names. For each baseline family:

- what it does
- what assumption it makes
- why that assumption breaks in the target setting

## Motivation

Good SE papers often state problems as P1/P2/P3, challenges, or limitations. Preserve those labels when present.

Each motivation item should include:

- the concrete limitation
- why it matters in real repositories or developer workflows
- which part of the proposed method addresses it

## Methodology

For each method component:

- Why is it needed?
- What exactly is the input and output?
- How is it implemented?
- What problem does it solve?
- Is there a formula, objective, reward, loss, or algorithm?
- How does it interact with the rest of the pipeline?

## Experiments

A strong SE-paper briefing must include:

- RQs exactly as stated or faithfully translated
- dataset statistics
- baselines and why they are fair
- metrics and what each metric measures
- training/evaluation setup
- main results
- ablations
- efficiency or sensitivity analysis if present
- case study or qualitative examples if present
- threats/limitations if the paper has them and the user wants a critical review

## Result Analysis Pattern

For each RQ:

```text
实验形式：作者比较了 A/B/C，在数据集 D/E 上使用指标 X/Y。
主要现象：方法在关键设置上达到 N，较最强基线提升 M。
结果分析：这说明某设计解决了某问题；如果某指标没有提升，也解释原因。
讲解落点：面试时可以说，结果证明该方法不是只在单一模型或单一数据集有效。
```

## Common Mistakes

- Only summarizing the abstract.
- Omitting tables because they are dense.
- Saying "效果更好" without key numbers.
- Listing a formula without explaining variables.
- Ignoring ablations.
- Ignoring negative or flat results.
- Treating case studies as decoration rather than evidence.
