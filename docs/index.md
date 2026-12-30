---
title: US Homeschool Laws API
---
# US Homeschool Laws API

Homeschool rules for all 50 US states and DC as plain JSON. Free, no key, no sign-up, and it works from the browser (CORS is open). Every rule links its official source, quotes it and gives the date it was read.

## Endpoints

Base URL: `https://year-bound.github.io/homeschool-laws/v1`

The same files are also on our own domain, `https://yearbound.org/api/homeschool-laws/v1` ([OpenAPI](https://yearbound.org/api/homeschool-laws/openapi.json)). Both need no key and send `Access-Control-Allow-Origin: *`.

| Call | What you get |
|---|---|
| [`/states.json`](v1/states.json) | The 51 jurisdictions, with a link to each |
| [`/states/TX.json`](v1/states/TX.json) | Every legal homeschool option in one state and its rules |
| [`/topics/notice.json`](v1/topics/notice.json) | One requirement across every state |
| [`/summary.json`](v1/summary.json) | One word per state for notice, days or hours, testing and records |
| [`/all.json`](v1/all.json) | The whole dataset |

State codes are two capital letters, and DC is included. Topics are [`notice`](v1/topics/notice.json), [`teacher`](v1/topics/teacher.json), [`subjects`](v1/topics/subjects.json), [`days_hours`](v1/topics/days_hours.json), [`assessment`](v1/topics/assessment.json) and [`records`](v1/topics/records.json).

There is an [OpenAPI file](openapi.json) too.

## Example

```js
const res = await fetch("https://year-bound.github.io/homeschool-laws/v1/states/TX.json");
const texas = await res.json();
for (const option of texas.options) {
  const notice = option.rules.find((r) => r.topic === "notice");
  console.log(option.name, "-", notice.rule, notice.source_url);
}
```

## Maps

![US tile map: 32 of the 50 states and DC require a notice to homeschool](maps/notice.svg)

Free to reuse with credit, as SVG: [notice](maps/notice.svg), [days or hours](maps/days_hours.svg), [testing](maps/assessment.svg), [records](maps/records.svg).

## Reading a rule

| Field | Meaning |
|---|---|
| `status` | `required`: an official source states a requirement. `none_in_law`: an official source says it is not required. `not_found`: we found no official statement, which does not mean there is no rule. |
| `rule`, `value` | The rule in plain words, and a short form |
| `source_title`, `source_url`, `quote` | The official source and its exact words |
| `read` | The date we read the source |
| `note` | How it works in practice, and any limit of the source |

## Good to know

- These are static files, so there is no rate limit of ours. [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) apply. For heavy use, download the [dataset](https://github.com/Year-bound/homeschool-laws).
- `v1` keeps its shape. When a state changes its rules the data changes, and `updated` says when.
- Using an AI assistant? The same data is a free [MCP server](https://yearbound.org/mcp-server): `https://yearbound.org/mcp`.
- It is compiled from official sources and is not legal advice. Check the linked source before you act.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit: "Source: Yearbound (yearbound.org/homeschool-laws-dataset)". Made by [Yearbound](https://yearbound.org), a homeschool planner and records app. Found a rule that looks wrong? [Open an issue](https://github.com/Year-bound/homeschool-laws/issues) or write to hello@yearbound.org.
