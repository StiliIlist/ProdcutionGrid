# Production Grid — Excel Portfolio Workbook

**Supporting portfolio project | Production operations**

This repository contains a production-grid spreadsheet. It is a potential example of production planning and operational organization.

[Download the original workbook](Prodcution%20Grid.xlsx) (approximately 24 MB).

## Management case brief
**Situation / task:** Coordinate production planning and investigate data-quality defects before operational reliance.

**Analysis / solution:** Structural workbook scan; Pareto analysis of stored errors; coordinate-level diagnostic register.

**Recommendation / illustrative result:** 63 sheets and 356,923 formula cells scanned; 4,358 stored error cells identified. No repair claimed.

**Validation and lessons:** Strict QA remains failed. Historical data and source ownership must be reviewed before any public redistribution.

[Continuous improvement history](IMPROVEMENT_LOG.md)

## Status
The workbook is preserved as uploaded. Its inputs, formulas, scheduling logic, macros if any, and calculation results have not been audited. Open a copy with appropriate spreadsheet security settings and review the model before relying on it. Detailed methodology and acceptance testing remain to be documented.

## Featured operations management portfolio
[Explore the curated portfolio](https://github.com/StiliIlist/vendor-scaled-operations-lab-Select-Public./blob/main/PORTFOLIO.md).


## Model review guide

The repository contains [Prodcution Grid.xlsx](Prodcution%20Grid.xlsx), a large spreadsheet. No other model documentation or source data files are present. Workbook internals could not be inspected through the current GitHub connection; do not infer the implemented sheets, formulas, automation or constraints from its title.

### Suggested review criteria (not claims about the workbook)
Document each sheet, input unit, planning horizon, demand, labor availability, machine capacity and scheduled quantities. For a basic capacity illustration, 8 paid hours × 80% productive utilization × 20 units/hour = 128 units of effective daily capacity; compare with demand and explain shortfall. This is a reference example, not a verified workbook calculation.

### Proposed acceptance tests
Open a safe copy, inventory formulas/macros and external links, test zero and peak demand, reconcile planned units to capacity, check formula errors and preserve the original. Record results before presenting the workbook as validated production planning evidence.

## Verified workbook QA and DMAIC corrective-action plan
The [initial automated audit](https://github.com/StiliIlist/ProdcutionGrid/actions/runs/46789987004) opened the original workbook and scanned 63 worksheets, 356,923 formula cells and 4,358 stored error cells across 15 worksheets. This is a structural scan, not Excel recalculation. Master Menu (3,432), Main Pack Out (716), and Dashboard WIP (192) account for 99.6% of stored errors. The remaining worksheets contain 18 errors. The strict quality gate failed; the original file remains unchanged.

**Define:** Establish which stored errors are expected missing-data markers versus broken calculations. **Measure:** [Workbook QA script](tests/workbook_qa.py) now produces worksheet-level counts and a cell-coordinate error register in Actions artifacts. **Analyze:** Prioritize the three high-concentration sheets and inspect upstream lookups, data types and references. These are investigation hypotheses, not confirmed causes. **Improve:** Correct validated causes in a separate working copy while preserving historical records, then reconcile downstream output. **Control:** Re-run the unchanged zero-literal-error gate and separately verify recalculation in Excel. Do not replace errors with zeros or suppress tests merely to obtain a green status.

## Continuous improvement history
[Improvement log](IMPROVEMENT_LOG.md) — dated changes, scoped QA evidence, unresolved defects and next actions.
