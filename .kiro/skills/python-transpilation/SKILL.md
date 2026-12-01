---
name: python-transpilation
description: Rules for transpiling Python code into Clean Architecture (domain, application, infrastructure) using pydantic. Use when converting or generating entities, value objects, use cases, DTOs, interface adapters, or controllers.
---

# Python Transpilation to Clean Architecture

Read `rules.yaml` in this directory before transpiling. It defines:

- `packages`: required dependencies
- `keywords`: the vocabulary of building blocks (entity, value_obj, usecase, dto, and so on)
- One section per building block, with its `description`, target `location`, and `translation` template

## Instructions

1. Identify which building block each piece of source code represents.
2. Place the output at the `location` given for that block in `rules.yaml`.
3. Apply the block's `translation` template and follow its `description`.
4. Keep dependencies pointing inward: domain depends on nothing external except pydantic.
