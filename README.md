# AI Skills

A personal library of Claude skills — reusable instruction sets that customize Claude's behavior for specific tasks.

## What Are Skills?

Skills are `.skill` files (packaged folders containing a `SKILL.md`) that Claude reads at runtime. They provide precise instructions, templates, and workflows that Claude follows automatically when triggered by relevant prompts.

## Skill Inventory

| Skill | Purpose | Triggers | Claude Project |
|-------|---------|----------|----------------|
| `company_feature_concept` | Generates branded, cited feature concept slides for job applications | "Build a feature concept slide for [company]" | Job Search |
| `resume_generator` | Generates ATS-optimized, one-page PDF resumes tailored to a job description | "Generate a resume for [job/company]" | Job Search |
| `cover_letter_skill` | Generates a matched, single-page cover letter alongside the resume for a given job description | "Write a cover letter for [job/company]" | Job Search |

## Installation

1. Download or package the skill folder as a `.skill` file:
   ```bash
   tar -czf company_feature_concept.skill -C . company_feature_concept/
   ```
2. Open your Claude project → Settings
3. Upload the `.skill` file under the skills section
4. The skill triggers automatically based on keyword matching

## Repo Structure

```
ai_skills/
├── README.md
├── .gitignore
├── company_feature_concept/
│   └── SKILL.md
├── resume_generator/
│   └── SKILL.md
└── cover_letter_skill/
    └── SKILL.md
```

## Updating Skills

When you iterate on a skill with Claude:
1. Download the updated `SKILL.md` from the conversation
2. Replace the file in this repo
3. Commit and push
4. Re-upload the `.skill` package to your Claude project

## Author

James Simonelli — [james.simonelli@outlook.com](mailto:james.simonelli@outlook.com)
