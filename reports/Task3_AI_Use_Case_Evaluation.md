# Task 3: AI Use Case Evaluation

## Overview

Below are five AI features that could add real value to an engineering software
platform like Expert Thermal / XThermal's. They are organized in two layers:
**foundation features** (#1 and #4) that provide fast prediction and grounded
knowledge, and **workflow/agentic features** (#2, #3, #5) that are built on top
of that foundation to actively assist the engineer during their work.

---

## 1. ML Surrogate Models for Fast Prediction

**Problem it solves:** Physics-based simulations (CFD, FEA, thermal network
models) can take minutes to hours per run. A surrogate model trained on
simulation outputs gives near-instant predictions, letting engineers iterate on
designs in real time instead of waiting for a full simulation on every change.

**Data required:** A dataset of (input parameters -> simulation outputs) pairs -
for example, the parameter sweep dataset built in Task 1 (TDP, air velocity,
TIM conductivity -> total thermal resistance, junction temperature).

**AI type:** Pure ML - regression models such as Linear Regression, Random
Forest, or Gradient Boosting, depending on how smooth or discontinuous the
underlying physics is (e.g., the laminar/turbulent transition in this project's
heat sink model).

**How to validate:** Hold-out test sets evaluated with MAE, RMSE, and R2 (as
done in Task 1), combined with periodic spot-checks against the full physics
simulation to catch surrogate drift when designs move outside the range the
model was trained on.

---

## 2. AI-Assisted Input Validation

**Problem it solves:** Engineers manually entering geometry or material
parameters can introduce unit errors, typos, or physically implausible values
(e.g., a TIM thickness of 10 mm instead of 0.1 mm) that silently produce
incorrect results downstream.

**Data required:** Historical valid input ranges per parameter, known unit
conventions, and physical constraints (e.g., realistic TIM conductivity is
typically 0.5-10 W/m.K for common thermal interface materials).

**AI type:** Primarily rule-based/statistical (workflow logic plus anomaly
detection on parameter ranges), optionally paired with GenAI to explain why
a flagged value looks wrong in plain language for the engineer.

**How to validate:** Test against a labeled set of known-good and known-bad
historical inputs, measuring both the false-positive rate (flagging valid but
unusual designs) and the false-negative rate (missing genuine errors).

---

## 3. Thermal Design Recommendations

**Problem it solves:** After running a simulation, engineers still have to
manually figure out what to change to hit a target - for example, "how do I
get junction temperature below 70C?" This feature would suggest concrete,
actionable design changes instead of leaving that translation to the engineer.

**Data required:** The surrogate model from Feature #1 (for fast "what-if"
evaluation), plus a library of past design iterations showing which parameter
changes historically improved which outcomes.

**AI type:** A combination - the ML surrogate provides fast evaluation of
candidate designs, wrapped in a lightweight optimization or agentic search loop
(e.g., gradient-based or Bayesian optimization) that searches the parameter
space toward the target.

**How to validate:** Compare AI-recommended designs against designs chosen by
experienced engineers on the same problem, and confirm that recommended
designs, when run through the full physics simulation (not just the
surrogate), actually meet the stated target.

---

## 4. Knowledge Retrieval from Engineering Documents (RAG)

**Problem it solves:** Engineers often need to reference technical documents,
past project reports, or datasheets - searching these manually across a large
archive is slow and error-prone.

**Data required:** A vector database built from the company's technical
documents, datasheets, and past project reports.

**AI type:** GenAI combined with Retrieval-Augmented Generation (RAG) - an LLM
answers questions grounded in retrieved document excerpts rather than relying
only on its general training knowledge.

**How to validate:** Build a test set of question/answer pairs with known
correct answers drawn from the source documents. Check that retrieved passages
match the expected source, and separately verify the LLM is not introducing
facts that aren't present in the retrieved content (hallucination check).

---

## 5. Result Summarization & Report Generation

**Problem it solves:** After a simulation or parameter sweep completes,
someone still has to manually write up a summary report for stakeholders -
repetitive, time-consuming work that pulls engineers away from design tasks.

**Data required:** Structured simulation outputs and metrics, plus a set of
example past reports to match the expected tone and format.

**AI type:** GenAI, embedded in a workflow-AI wrapper that triggers
automatically once a simulation or sweep completes and populates a report
template with the results.

**How to validate:** Track the human review/edit rate on generated reports -
a good system should require only minor edits from the engineer, not a full
rewrite, before the report is usable.

---

## Summary

| Feature | Problem Solved | AI Type | Layer |
|---|---|---|---|
| ML Surrogate Models | Slow simulations | ML | Foundation |
| Knowledge Retrieval (RAG) | Slow manual document search | GenAI + RAG | Foundation |
| AI-Assisted Input Validation | Silent input errors | Rule-based + optional GenAI | Workflow |
| Thermal Design Recommendations | Manual trial-and-error design iteration | ML + optimization/agentic search | Workflow/Agentic |
| Result Summarization & Reports | Manual, repetitive report writing | GenAI + Workflow AI | Workflow |

The two foundation features (fast prediction and grounded knowledge retrieval)
make the three workflow-level features possible - recommendations and
summarization are only as good as the surrogate model and knowledge base they
draw on. This mirrors the distinctions covered in Task 2: standalone ML models
and RAG systems become significantly more valuable once integrated into the
platform's actual workflow, where they can act directly on live data rather
than requiring an engineer to manually shuttle information in and out.