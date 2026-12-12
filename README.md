# AI/ML Skill Tag Evaluation – Priberry

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Evaluation-orange?style=for-the-badge)
![NLP](https://img.shields.io/badge/NLP-Skill%20Extraction-blue?style=for-the-badge)
![Data Science](https://img.shields.io/badge/Data%20Science-Analytics-purple?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

An end-to-end AI/ML evaluation project designed to measure the accuracy, reliability and effectiveness of automated skill tagging in job descriptions.

**Project Type:** Data Science Technical Assessment  
**Organization:** Priberry  
**Domain:** Artificial Intelligence, NLP and Recruitment Analytics  
**Dataset:** 50 synthetic job descriptions  
**Evaluation Approach:** Required-skill ground-truth annotation

---

## 1. Project Overview

Modern recruitment platforms use artificial intelligence and natural language processing to extract relevant skills from job descriptions and match candidates with suitable opportunities.

Incorrect skill predictions can recommend unsuitable jobs, while missing skills can prevent qualified candidates from discovering relevant opportunities.

This project evaluates an existing AI-based skill tagging system against a predefined skill vocabulary and labeled ground truth.

The evaluation measures model performance, identifies recurring failure patterns and proposes a practical improvement strategy.

## 2. Project Objectives

- Evaluate all 50 job descriptions.
- Establish a consistent skill annotation methodology.
- Identify correct, incorrect and missing skill tags.
- Normalize synonymous skill names.
- Differentiate required skills from optional skills.
- Calculate precision, recall, F1 score and missed skill rate.
- Identify three major model failure patterns.
- Recommend a measurable model improvement.
- Ensure reproducibility of the evaluation.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Evaluation and metric calculation |
| Natural Language Processing | Skill interpretation and normalization |
| CSV | Dataset and annotation storage |
| JSON | Structured evaluation metrics |
| Statistical Analysis | Model performance measurement |
| Git and GitHub | Version control and documentation |
| Markdown | Technical documentation |

## 4. Dataset Description

The project uses two supplied synthetic datasets. No real personal information is included.

### Job Descriptions Dataset

**File:** `data/job-descriptions-tagged.csv`

Contains 50 job descriptions and their corresponding model-generated skill tags.

### Skill Vocabulary Dataset

**File:** `data/skill-list.csv`

Contains 54 approved skills that define the permitted vocabulary for skill tagging.

### Dataset Summary

| Attribute | Count |
|---|---:|
| Job descriptions | 50 |
| Approved skills | 54 |
| Normalized predicted tags | 200 |
| Required ground-truth skills | 177 |

## 5. Evaluation Methodology

The evaluation uses a required-skill annotation policy to measure whether the predicted tags accurately represent the essential qualifications mentioned in each job description.

### Correct Tags — True Positives (TP)

A predicted skill is considered correct when:

- It is supported by the job description.
- It represents a required skill.
- It belongs to the approved vocabulary or maps to an accepted synonym.

### Incorrect Tags — False Positives (FP)

A predicted skill is considered incorrect when:

- It is not supported by the job description.
- It falls outside the approved vocabulary without a valid mapping.
- It is only mentioned as an optional or preferred qualification under the required-only evaluation policy.

### Missing Skills — False Negatives (FN)

A skill is considered missing when:

- It is explicitly required in the job description.
- It belongs to the approved vocabulary.
- The model fails to predict it.

### Synonym Handling

Equivalent skill names are normalized to their approved canonical forms before comparison.

Ambiguous terms are not automatically treated as equivalent without sufficient evidence.

### Optional Skill Handling

Skills described as preferred, desirable, beneficial or nice to have are separated from mandatory qualifications.

An alternative evaluation that includes optional skills as positives is provided to account for different recruitment matching policies.

## 6. Evaluation Workflow

```mermaid
flowchart TD
    A[Job Descriptions] --> C[Data Validation]
    B[Approved Skill Vocabulary] --> C
    C --> D[Ground Truth Annotation]
    D --> E[Skill Normalization]
    E --> F[Required and Optional Skill Separation]
    F --> G[Predicted vs Actual Skill Comparison]
    G --> H[True Positives]
    G --> I[False Positives]
    G --> J[False Negatives]
    H --> K[Performance Metrics]
    I --> K
    J --> K
    K --> L[Failure Pattern Analysis]
    L --> M[Model Improvement Strategy]
```

## 7. Evaluation Results

| Performance Metric | Result |
|---|---:|
| Job descriptions evaluated | 50 |
| Correct predictions (TP) | 151 |
| Incorrect predictions (FP) | 49 |
| Missing required skills (FN) | 26 |
| Precision | 75.50% |
| Recall | 85.31% |
| F1 Score | 80.11% |
| Missed skill rate | 14.69% |
| Completely correct descriptions | 10 / 50 |
| Exact-match rate | 20.00% |

### Performance Overview

![Precision](https://img.shields.io/badge/Precision-75.50%25-blue?style=for-the-badge)
![Recall](https://img.shields.io/badge/Recall-85.31%25-green?style=for-the-badge)
![F1 Score](https://img.shields.io/badge/F1%20Score-80.11%25-orange?style=for-the-badge)
![Missed Skills](https://img.shields.io/badge/Missed%20Skills-14.69%25-red?style=for-the-badge)

### Precision

Precision measures the proportion of predicted skill tags that are correct.

**Precision = TP / (TP + FP)**

151 / (151 + 49) = **75.50%**

### Recall

Recall measures the proportion of required skills successfully identified by the model.

**Recall = TP / (TP + FN)**

151 / (151 + 26) = **85.31%**

### F1 Score

The F1 score represents the harmonic mean of precision and recall.

**F1 = 2 × Precision × Recall / (Precision + Recall)**

**F1 Score = 80.11%**

### Missed Skill Rate

The missed skill rate measures the proportion of required skills that the model failed to identify.

**Missed Skill Rate = FN / (TP + FN)**

26 / 177 = **14.69%**

### Exact-Match Rate

Only 10 of the 50 job descriptions contain a completely correct required-skill tag set.

**Exact-Match Rate = 20.00%**

## 8. Model Failure Analysis

The evaluation identifies three major failure patterns.

### Failure Pattern 1: Optional Skills Classified as Required

The model sometimes treats preferred or desirable qualifications as mandatory requirements.

| Job Description | Incorrect Required Tag |
|---|---|
| JD004 | SEO |
| JD050 | Interviewing |

**Observed count:** 20 incorrect tags.

**Impact:** Qualified candidates may be incorrectly excluded from suitable opportunities.

### Failure Pattern 2: Unsupported or Out-of-Vocabulary Predictions

The model generates tags that are unsupported by the description or do not map to the approved skill vocabulary.

| Job Description | Incorrect Tag |
|---|---|
| JD025 | Kubernetes |
| JD008 | Time Management |

**Observed count:**

- Outside-vocabulary or ambiguous tags: 17
- Unsupported approved-vocabulary tags: 12

**Total:** 29 incorrect tags.

**Impact:** Inaccurate candidate matching and reduced reliability of recruitment recommendations.

### Failure Pattern 3: Missing Required Skills

The model fails to extract some explicitly required qualifications.

| Job Description | Missing Skills |
|---|---|
| JD043 | PostgreSQL, REST APIs |
| JD049 | Microsoft Excel, Customer Support |

**Observed count:** 26 missing required skills.

**Impact:** Relevant candidate-job matches may be overlooked, and required qualifications may not be represented accurately.

## 9. Error Distribution

| Error Category | Count | Share of False Positives |
|---|---:|---:|
| Optional skills treated as required | 20 | 40.82% |
| Outside-vocabulary or ambiguous tags | 17 | 34.69% |
| Unsupported approved-vocabulary tags | 12 | 24.49% |
| Total incorrect predictions | 49 | 100% |

In addition to the 49 incorrect predictions, the model missed 26 required skills.

The results indicate that improving prediction precision should be a priority while maintaining or improving recall.

## 10. Recommended Model Improvement

### Vocabulary-Constrained, Evidence-Based Skill Extraction

The proposed improvement is to introduce a structured extraction and validation pipeline that requires textual evidence for each predicted skill and distinguishes mandatory qualifications from optional qualifications.

### Proposed Architecture

```mermaid
flowchart TD
    A[Input Job Description] --> B[Text Processing]
    B --> C[Skill Extraction]
    C --> D[Textual Evidence Validation]
    D --> E[Synonym Normalization]
    E --> F[Approved Vocabulary Validation]
    F --> G[Requirement Classification]
    G --> H[Required Skills]
    G --> I[Optional Skills]
    H --> J[Candidate Eligibility Matching]
    I --> K[Candidate Ranking]
```

### Expected Benefits

- Reduced unsupported skill predictions.
- Improved consistency of skill terminology.
- Better separation of required and optional qualifications.
- More accurate candidate-job matching.
- Greater interpretability of model predictions.
- Reduced risk of incorrectly excluding qualified candidates.

## 11. Model Validation Strategy

The proposed improvement should be evaluated against an independently annotated test dataset using the same evaluation policy.

| Metric | Baseline | Proposed Target |
|---|---:|---:|
| Precision | 75.50% | ≥90% |
| Recall | 85.31% | ≥85.31% |
| Optional skills incorrectly classified as required | 20 | 0 |
| Exact-match rate | 20.00% | Improvement over baseline |

These targets represent proposed acceptance criteria, not experimentally measured improvements.

The improved model should be compared with the original baseline using identical test descriptions, vocabulary and annotation rules.

## 12. Project Structure

```text
Priberry_Skill_Tag_Assessment/
│
├── data/
│   ├── job-descriptions-tagged.csv
│   └── skill-list.csv
│
├── analysis.py
├── labels.csv
├── metrics.json
├── output.txt
├── report.pdf
└── README.md
```

## 13. Installation and Execution

### Prerequisites

- Python 3
- Git
- VS Code or another Python-compatible editor

### Step 1: Clone the Repository

```bash
git clone https://github.com/Navanethank/Priberry_Skill_Tag_Assessment.git
```

### Step 2: Navigate to the Project

```bash
cd Priberry_Skill_Tag_Assessment
```

### Step 3: Execute the Evaluation

```bash
python analysis.py
```

The project uses Python's standard library and does not require additional third-party dependencies.

### Step 4: Review the Results

The evaluation outputs include:

- Correct skill tags
- Incorrect skill tags
- Missing required skills
- Ground-truth annotations
- Precision
- Recall
- F1 score
- Missed skill rate
- Error analysis

## 14. Project Deliverables

| File | Description |
|---|---|
| [analysis.py](analysis.py) | Reproducible Python evaluation script |
| [labels.csv](labels.csv) | Evaluation labels for all 50 job descriptions |
| [metrics.json](metrics.json) | Structured performance metrics |
| [output.txt](output.txt) | Evaluation execution results |
| [report.pdf](report.pdf) | One-page technical assessment report |
| [Job Descriptions](data/job-descriptions-tagged.csv) | Original synthetic dataset |
| [Skill Vocabulary](data/skill-list.csv) | Approved skill vocabulary |

## 15. Limitations

- The evaluation uses only 50 synthetic job descriptions.
- Synthetic descriptions may not represent real-world linguistic complexity.
- Ground-truth annotation involves interpretation of skill requirements.
- The annotations have not been independently verified by multiple human reviewers.
- The required-only policy may differ from platforms that use optional skills for candidate ranking.
- The proposed model improvement has not been implemented or experimentally validated.
- Production-level model performance cannot be inferred from this dataset alone.

## 16. Reproducibility

The original datasets, evaluation labels, Python source code and calculated outputs are included in the project.

The evaluation can be rerun without external APIs, credentials or additional datasets.

The documented annotation policy provides a consistent basis for reviewing and reproducing the reported metrics.

## 17. AI Usage Disclosure

ChatGPT assisted with the evaluation methodology, skill annotation, Python implementation, performance calculations, failure analysis, technical report and project documentation.

The analysis was based on the supplied synthetic datasets. The generated evaluation was executed in the assistant environment.

No independent applicant-authored modifications or human verification are claimed in this documentation.

## 18. Conclusion

The evaluation demonstrates that the AI-based skill tagging model achieves 75.50% precision, 85.31% recall and an F1 score of 80.11%.

Although the model identifies most required skills, incorrect predictions, optional skill misclassification and missing qualifications reduce its reliability for recruitment matching.

A vocabulary-constrained, evidence-based extraction pipeline with explicit requirement classification is proposed to improve prediction quality and support more reliable candidate-job matching.

---

**Artificial Intelligence | Machine Learning | NLP | Data Science | Model Evaluation**

Prepared as an anonymous technical assessment using synthetic data.
