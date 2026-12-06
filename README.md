# Offline-first UI Skills

A focused set of three skills for improving existing HTML drafts into polished, offline-ready deliverables.

## Included skills

- [`offline-html-ui`](skills/offline-html-ui/SKILL.md): Refine an existing HTML draft while preserving its purpose and behavior. Deliver a self-contained HTML file with inline CSS/JavaScript and inline SVG where appropriate; avoid runtime network dependencies.
- [`baseline-ui`](skills/baseline-ui/SKILL.md): Improve visual hierarchy, spacing, typography, layout, and responsive behavior while respecting the draft's existing stack and visual identity.
- [`ui-skills-root`](skills/ui-skills-root/SKILL.md): Route an interface task to the smallest useful skill set. For offline HTML polish, it selects `offline-html-ui` first and `baseline-ui` second.

## Apply only these skills

Install the three skills by name:

```sh
npx skills add ary0km/skills --skill offline-html-ui --skill baseline-ui --skill ui-skills-root
```

For an existing HTML draft, provide the file to your coding assistant and ask for an offline-first visual polish. The router will use `offline-html-ui` and `baseline-ui`; the finished page should open locally with `file://` and avoid remote fonts, CDNs, external scripts/styles, and runtime network calls. Review the produced page and its offline constraints before sharing.
