---
name: skill-creation-context
description: Use the Agent Skills specification and authoring guides to create or review SKILL.md files, tune skill activation, evaluate outputs, bundle scripts, or implement skill discovery in an agent.
license: MIT
metadata:
  author: MARMOTatZJU
  version: "0.1"
---

# Sources

- [Agent Skills](https://agentskills.io/), accessed on 2026/12/14

# Tips

- make the created skill self-contained
  - gather all essential resources under the skill's directory in a structural way
    - essential resources: specifications/workflows/templates/examples/etc.
  - refer to [Directory structure](references/specification.md#directory-structure) for directory layout specification
  - maintain appropriate indexes at locations such as
    - the root `SKILL.md`
    - etc.
- apply the "progressive disclosure" principle, i.e.:
  - break down the main body into sections
  - save section contents under the `references` folder of the skill
  - build their indexes in the `SKILL.md` with informative titles and descriptions
- save the examples/templates in the sources under the `assets` folder of the skill
  - make a TOC of the assets in a seperate markdown file under `references` folder
    - mention this markdown file in `SKILL.md`
  - for media files (e.g. images), try to call tools like OCR to transform them into textual files (markdown/csv/etc.)
- discover procedural workflows within source materials
  - to specify workflows in the created skill, refer to [Checklists for multi-step workflows](references/skill-creation/best-practices.md#checklists-for-multi-step-workflows)

# Writing

Explore the skill [`$asd-ste100-writing-context`](../asd-ste100-writing-context/)

Apply the core ideas of ASD-STE100 writing guidelines during the skill creation.

If skill are created in languages other than English, adapt the guidelines to the target languages.

Keep all filenames in English to avoid potential conflicts with the file system.

While applying the writing guidelines, avoid making any information loss.

# Skill creation context

Use the specification to check format requirements. For authoring decisions, choose the guide that matches the issue. A skill that fails to activate calls for the description guide. A skill that activates but gives poor results calls for the output evaluation guide.

## Table of contents

- [Agent Skills Overview](references/home.md)
- [Specification](references/specification.md)
- [Client Showcase](references/clients.md)

### For skill creators

- [Quickstart](references/skill-creation/quickstart.md)
- [Best practices for skill creators](references/skill-creation/best-practices.md)
- [Optimizing skill descriptions](references/skill-creation/optimizing-descriptions.md)
- [Evaluating skill output quality](references/skill-creation/evaluating-skills.md)
- [Using scripts in skills](references/skill-creation/using-scripts.md)

### For client implementors

- [How to add skills support to your agent](references/client-implementation/adding-skills-support.md)
