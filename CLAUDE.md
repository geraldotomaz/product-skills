# CLAUDE.md

Guidance for Claude Code (and humans) working inside this repository.

This repo is a public library of Claude Code skills for product teams. It is
read by strangers, so every change must keep it generic, accurate and free of
any company's private data.

## Layout

```
skills/<category>/<skill>/SKILL.md     the skill itself
skills/<category>/<skill>/references/  detail loaded only when needed
skills/<category>/<skill>/scripts/     helpers (only where a skill needs them)
map/build_map.py                       builds map/index.html and the README catalog
map/template.html                      map UI (data injected at /*__DATA__*/null)
map/pipelines.json                     phases, category colours, curated pipelines
map/catalog.json                       README catalog: title and one-line summary per skill
extras/<category>/<skill>/             stack-specific skills, not in the default install
.claude-plugin/marketplace.json        one Claude Code plugin per category
tools/validate.py                      checks skills, pipelines, marketplace, secrets
```

Categories in use: `ai`, `design`, `growth`, `gtm`, `legal`, `product`,
`research`, `review`, plus `engineering` under `extras/`. Adding a category
means adding it to `category_phase` and the colour map in `map/pipelines.json`
and a plugin entry in `.claude-plugin/marketplace.json`.

## Writing a skill

- **Frontmatter:** `name` (kebab-case, same as the folder), `description`,
  `version`, `license: MIT`.
- **Description:** what the skill does, then "Use when ..." with concrete
  triggers, including phrases a user would actually type. Claude Code picks
  skills by this text, so be specific.
- **Catalog entry:** add the skill to `map/catalog.json` with a human title
  and one short line saying what it helps the reader do (the README catalog
  is built from it; the description stays the trigger text for Claude).
- **Length:** `SKILL.md` stays around 300 lines or less. Move long detail,
  templates and worked examples into `references/` and link them from the
  skill body.
- **One owner per concept.** Before adding content, check whether another
  skill already owns it and link to that skill by name in backticks
  (for example `pricing`). The map draws those mentions as links.
- **Humans stay in charge.** Any step that publishes, sends, spends money,
  deploys, changes prices or touches production stops for explicit human
  approval. Say so in the skill.
- **Evidence over opinion.** Numbers carry a source or are labelled as
  assumptions; confidence is stated.
- **Scripts:** standard library where possible, configuration from a config
  file or environment variables, never a hard-coded key, path or account.
  Respect rate limits and stop on 403/429 rather than working around them.

## Content rules (non-negotiable)

- **Examples are fictional.** Use the made-up company "Acme Learning" or
  similar. No real company data, customers, metrics, internal IDs, URLs,
  incident history or people's names.
- **No secrets.** No tokens, keys, `.env` contents or private email addresses,
  not even in examples. Use obvious placeholders.
- **Methods, not sources.** Skills may apply well-known product methods, but
  do not name the course or provider they were learned from, do not add
  "further reading" lines pointing at paid programs, and do not copy course
  text. Do not claim the author invented a well-known framework.
- **Third-party work.** Do not paste text from other people's skills, agents
  or docs. Rewrite from your own understanding, and credit adapted work in
  `CREDITS.md`.
- **Provenance.** Each `SKILL.md` ends with an HTML comment such as
  `<!-- provenance: ... -->` saying where it came from. Keep it when editing.

## After any change

```bash
python3 map/build_map.py
python3 tools/validate.py
claude plugin validate --strict .
```

This regenerates `map/index.html` and the catalog table in `README.md`
between `<!-- catalog:start -->` and `<!-- catalog:end -->`. Never edit that
table by hand. `tools/validate.py` (also run in CI) checks names, descriptions,
length, links, pipeline references, marketplace coverage, secrets and emails.
Then check by hand:

- no skill mentions a skill that was removed (`grep -rn "<old-name>" skills extras map`);
- the map opens without console errors (serve `map/` with
  `python3 -m http.server` and open `index.html`).

## Commits

Use the author's GitHub noreply identity, never a work or private address.
Do not push, create releases or change repository settings without the
owner's explicit approval.
