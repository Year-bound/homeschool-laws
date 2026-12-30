# US homeschool laws by state

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-year-bound-homeschool-laws-6e77aa33/badge.svg)](https://www.tensorblock.co/mcp/servers/github-year-bound-homeschool-laws-6e77aa33)

An open dataset of homeschool rules for all 50 US states and DC. It is organised by legal option and topic, and every rule is backed by an official source and an exact quote.

Browse it on the web: **[yearbound.org/homeschool-laws-dataset](https://yearbound.org/homeschool-laws-dataset)**

Also on [Zenodo](https://doi.org/10.5281/zenodo.25775846) (DOI `10.5281/zenodo.25775846`) and [Kaggle](https://www.kaggle.com/datasets/yearbound/us-homeschool-laws-by-state-50-states-and-dc).

## What's in it

Rows are organised by state, homeschool option and topic (a few topics have more than one row). The topics are:

| Topic | What it answers |
|---|---|
| `notice` | What you file, with whom, and when |
| `subjects` | Subjects the law requires |
| `days_hours` | Required days or hours of instruction |
| `assessment` | Testing or evaluation rules |
| `records` | Records you must keep |
| `teacher` | Parent or teacher qualifications |

This release has 516 rows across 51 jurisdictions:

| Status | Rows | Meaning |
|---|---|---|
| `required` | 264 | An official source states a requirement |
| `none_in_law` | 88 | An official source says it is not required |
| `not_found` | 164 | No official statement found |

A `not_found` row means we could not find an official source that answers that topic for that option, so we left it blank rather than guess. It does not mean the state has no rule.

## Files

- `data/us-homeschool-rules.csv`
- `data/us-homeschool-rules.json`: the same rows, plus `license`, `source` and `updated` fields

Columns: `state, option_id, option_name, legal_basis, topic, rule, value, status, source_title, source_url, quote, read, note`

## Free JSON API

The same data as static JSON, with no key: `https://year-bound.github.io/homeschool-laws/v1/states/TX.json`. See the [API docs](https://year-bound.github.io/homeschool-laws/). Also on our own domain: `https://yearbound.org/api/homeschool-laws/v1/states/TX.json` (CORS open). Rebuild it with `python3 scripts/build_api.py` after changing `data/`.

AI assistants can use the free [MCP server](https://yearbound.org/mcp-server) at `https://yearbound.org/mcp`.

## How it was built

- **Official sources only.** Every row comes from the state's own code, an enacted bill, the state education department's site, or a school district's or county's own homeschool page. Secondary summaries are never used as a source.
- **Law and practice.** Where the law names one office but filings are handled elsewhere in practice (for example a district's home education office), the `note` gives both. A practice detail we could only find in an unofficial source is marked unconfirmed in the `note`, with "check with your district".
- **Exact wording.** Each row quotes the source word for word (40 words or fewer) and records the date it was read (`read`).
- **Reviews.** The first release was checked by a second reviewer for 43 jurisdictions. In December 2026 all 51 were compared with a second, law-by-law review, and every new or changed quote was found on its official source on 2026-12-29.
- **Flagged limits.** Where the source is an enacted bill rather than the compiled code, or an archived copy, the `note` field says so.

## License and credit

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data is free to use, share and change, including commercially. Please credit it as:

> Source: Yearbound (yearbound.org/homeschool-laws-dataset)

Suggested citation:

> Yearbound. (2026). US homeschool laws by state: open dataset (updated 2026-12-29). https://yearbound.org/homeschool-laws-dataset. https://doi.org/10.5281/zenodo.25775846. CC BY 4.0.

## Changes

- **2026-12-29:** Added Colorado, Kentucky and Louisiana. The dataset now covers all 50 states and DC, with 516 rows. Every state was also compared with a second, law-by-law review, and rows were corrected where it found a rule we had missed.
- **2026-12-11:** 94 rows in 44 states corrected after a Florida homeschool evaluator showed where the first release followed the statute but not practice. Notices now name where they are filed in practice, records rules quote the law's full lists instead of narrower paraphrases, rarely used legal routes are labelled as such, and the evaluation date in Florida follows the Florida Department of Education's FAQ.
- **2026-12-08:** first release.

## Corrections

If a rule is wrong or out of date, [open an issue](../../issues) or email hello@yearbound.org. Please include a link to the official source.

**This is not legal advice.** It is a summary to help you find and read the law yourself.
