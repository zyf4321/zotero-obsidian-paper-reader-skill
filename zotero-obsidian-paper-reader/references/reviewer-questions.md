# Reviewer Questions Framework

Answer these four questions for every paper.

## 1. What problem is it really trying to solve?

Look past the abstract wording. Identify the practical bottleneck:

- missing spatial context
- missing mechanical measurements
- weak link between organ-scale perturbation and cell-level response
- lack of validation across data modalities
- computational pipeline gap

Write this as one plain-language paragraph before adding technical detail.

## 2. What contribution does it claim?

Separate claimed contribution types:

- conceptual framing
- new method or pipeline
- new dataset
- new biological finding
- new clinical or translational implication

Do not overstate. If it is a commentary or conference abstract, say so.

## 3. Where will reviewers most likely attack it?

Check for:

- inferred rather than directly measured mechanics
- 2D section versus 3D tissue reality
- cell segmentation sensitivity
- small sample size or limited tissue regions
- spatial alignment error between modalities
- correlation versus causation
- ligand-receptor predictions without perturbation
- unclear statistical choices or multiple testing
- missing independent validation

Be strict but fair. Distinguish fatal weaknesses from normal limitations.

## 4. What should a same-field graduate student read closely or skip?

Classify reading priority:

- Must read: central figures, core workflow, main biological claim.
- Second pass: methods, statistics, supplementary robustness checks.
- Can skip first: dense implementation details, long citation background, secondary supplements.

Tie advice to the user's goal. For novice users, prioritize conceptual diagrams and result logic before formulas.
