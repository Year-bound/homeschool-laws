# US homeschool laws by state

An open dataset of homeschool rules for 47 US states and DC. It is organised by legal option and topic, and every rule is backed by an official source and an exact quote.

Browse it on the web: **[yearbound.org/homeschool-laws-dataset](https://yearbound.org/homeschool-laws-dataset)**

## What's in it

There is one row per state, homeschool option and topic. The topics are:

| Topic | What it answers |
|---|---|
| `notice` | What you file, with whom, and when |
| `subjects` | Subjects the law requires |
| `days_hours` | Required days or hours of instruction |
| `assessment` | Testing or evaluation rules |
| `records` | Records you must keep |
| `teacher` | Parent or teacher qualifications |

This release has 451 rows across 48 jurisdictions:

| Status | Rows | Meaning |
|---|---|---|
| `required` | 203 | An official source states a requirement |
| `none_in_law` | 56 | An official source says it is not required |
| `not_found` | 192 | No official statement found |

A `not_found` row means we could not find an official source that answers that topic for that option, so we left it blank rather than guess. It does not mean the state has no rule.

**Not yet included:** Colorado, Kentucky and Louisiana. Their official sites could not be read when this release was built. We'll add them once we can check them against the source.

## Files

- `data/us-homeschool-rules.csv`
- `data/us-homeschool-rules.json`: the same rows, plus `license`, `source` and `updated` fields

Columns: `state, option_id, option_name, legal_basis, topic, rule, value, status, source_title, source_url, quote, read, note`

## How it was built

- **Official sources only.** Every row comes from the state's own code, an enacted bill, the state education department's site, or a school district's or county's own homeschool page. Secondary summaries are never used as a source.
- **Law and practice.** Where the law names one office but filings are handled elsewhere in practice (for example a district's home education office), the `note` gives both. A practice detail we could only find in an unofficial source is marked unconfirmed in the `note`, with "check with your district".
- **Exact wording.** Each row quotes the source word for word (40 words or fewer) and records the date it was read (`read`).
- **Two reviews.** For 43 jurisdictions, a second reviewer checked every row against its source. For Alabama, California, Michigan and Rhode Island, the quotes were checked word for word in a regular browser, because those sites block automated readers.
- **Flagged limits.** Where the source is an enacted bill rather than the compiled code, or an archived copy, the `note` field says so.

## License and credit

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data is free to use, share and change, including commercially. Please credit it as:

> Source: Yearbound (yearbound.org/homeschool-laws-dataset)

Suggested citation:

> Yearbound. (2026). US homeschool laws by state: open dataset (updated 2026-12-11). https://yearbound.org/homeschool-laws-dataset. CC BY 4.0.

## Changes

- **2026-12-11:** 94 rows in 44 states corrected after a Florida homeschool evaluator showed where the first release followed the statute but not practice. Notices now name where they are filed in practice, records rules quote the law's full lists instead of narrower paraphrases, rarely used legal routes are labelled as such, and the evaluation date in Florida follows the Florida Department of Education's FAQ.
- **2026-12-08:** first release.

## Corrections

If a rule is wrong or out of date, [open an issue](../../issues) or email hello@yearbound.org. Please include a link to the official source.

**This is not legal advice.** It is a summary to help you find and read the law yourself.
