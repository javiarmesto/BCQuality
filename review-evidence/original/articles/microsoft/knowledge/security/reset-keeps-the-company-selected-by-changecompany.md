---
bc-version: [all]
domain: security
keywords: [changecompany, reset, company-isolation, record, cross-company, clear]
technologies: [al]
countries: [w1]
application-area: [all]
---

# Reset keeps the company selected by ChangeCompany

## Description

A record variable redirected with `ChangeCompany` still reads the selected company's data after `Reset()`. A later lookup meant for the current company can succeed against the wrong row when both companies use the same key. This matters even when the caller can legitimately read both companies.

## Best Practice

For company-specific tables, use separate record variables for the remote lookup and the current-company lookup. When reusing a redirected variable, explicitly call `ChangeCompany()` without an argument to restore the current company before the local lookup. Review the intended company at each use, including variables passed by reference.

See sample: [`reset-keeps-the-company-selected-by-changecompany.good.al`](reset-keeps-the-company-selected-by-changecompany.good.al).

## Anti Pattern

A routine reads a remote row, calls `Reset()` and looks up a purportedly local row on the same variable. Flag this when the next operation must run against current-company data. A reset followed by another intentionally remote read is valid.

See sample: [`reset-keeps-the-company-selected-by-changecompany.bad.al`](reset-keeps-the-company-selected-by-changecompany.bad.al).

## References

- [Record.ChangeCompany remarks and optional company name](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-changecompany-method)
- [Record.Reset effects](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-reset-method)
