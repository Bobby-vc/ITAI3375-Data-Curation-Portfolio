# Governance and Compliance Plan for an AI Scheduling Tool

**Original course item:** Lab 12, Build a Governance and Compliance Plan (Module 12, November 2026)

## What this is

A governance plan for ShiftDraft, a hypothetical AI tool that forecasts staffing needs and drafts weekly schedules for an 18 store Texas clothing chain with about 520 hourly associates, around 64 of them minors. The company is made up. The laws are real.

## Key decisions

* **The rules that matter most aren't privacy laws.** They're child labor and employment rules, because the data includes minors and the output decides people's hours. I checked 13 rules: 5 apply, 3 apply only under certain conditions, 5 don't. I listed the ones that don't apply on purpose, because the obvious guess for an AI project is a privacy law, and in Texas the main one doesn't cover this data.
* **Hard limits in code, not in a policy document.** Federal limits on hours for 14 and 15 year olds, and Texas's ban on them loading or unloading trucks, which is exactly what shipment days need.
* **What I chose not to collect:** the free text availability note (where people write about doctor visits, religious services, pregnancy, or custody schedules), fingerprint templates, person level attendance, individual pay rates, and productivity scores (out of version 1 entirely).
* **A store manager approves every schedule.** ShiftDraft can't publish one on its own.

## Files

* governance_compliance_plan.pdf: the full plan, with data inventory, regulatory mapping, controls, retention schedule, and fairness checks

## Reflection

This is the closest artifact to my real job. I supervise a stockroom, and shipment days are when we most need extra hands, which is exactly where a naive optimizer would break Texas child labor law. Knowing that from the floor is why the Texas rule ended up as a hard limit instead of a footnote.

The hardest part was deciding what to leave out, especially productivity data, which a manager would want and which creates real discrimination risk. What I'd change: I'm not a lawyer, and this plan has never been tested against a real week's schedule. Before anyone built it, I'd want an employment lawyer's read and a dry run on a past schedule to see how often the hard limits actually bite.
