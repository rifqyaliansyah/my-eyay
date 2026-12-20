# my-eyay

Claude Code plugins for building web apps.

| Plugin | What it does | Command |
|---|---|---|
| `ui-text-density` | Asks for a text level (minimal / medium / rich) and, on marketing pages, a copywriting style before writing UI; removes label-repeating helper text and AI clichés | runs on its own when you build or change UI · `/ui-text-density:ui-text-density` |
| `workflow` | Builds a feature in tested stages across sessions, tracked in a temporary `_tasks/<feature>/` folder | `/workflow:feature-steps <feature>` to start; later just say "kerjakan tahap 2 login" |

Both answer in the language you use when you call them.

## Install

```bash
claude plugin marketplace add <github-username>/<repo-name>
claude plugin install ui-text-density@my-eyay
claude plugin install workflow@my-eyay
```

Install either one alone if you only want that one. To try without installing, clone the repo and run `claude --plugin-dir ./plugins/<plugin-name>`.

## ui-text-density

- **Minimal**: labels and titles only. Placeholders show formats, errors stay short.
- **Medium**: adds helper text only where something could confuse.
- **Rich**: explanations in most places, never repeating what is visible.
- **Styles** (marketing pages only): Professional & formal, Casual & friendly, Persuasive / sales, Short & punchy.
- At every level: buttons say what happens, errors say how to fix them, no clichés, varied landing-page sections, no invented facts.

## workflow — feature-steps

```
_tasks/                  # temporary, added to .gitignore
└── login/
    ├── login.md         # plan: research, decisions, steps (approved before coding)
    ├── step1_done.md    # written after you confirm step 1 passed your testing
    └── step2_done.md
```

1. `/workflow:feature-steps login`: Claude reads the project, then asks which standard features to include, whether to research first, and whether to compare competitors. It writes `login.md` and waits for your approval.
2. "kerjakan tahap 1 login": Claude reads the plan and all done files, does only that step, and reports what changed, how to test it step by step, and test data.
3. You test. When you say it's OK, Claude writes `step1_done.md`. Start a new session for the next step.
4. When every step is done, Claude gives a final summary with an end-to-end test and offers to delete the folder.

Asking for a step whose earlier step has no done file makes Claude warn you and ask first.

## Layout

```
.claude-plugin/marketplace.json
plugins/
├── ui-text-density/
│   ├── .claude-plugin/plugin.json
│   ├── skills/ui-text-density/{SKILL.md, references/examples.md}
│   └── evals/
└── workflow/
    ├── .claude-plugin/plugin.json
    ├── skills/feature-steps/SKILL.md
    └── evals/
```

## Testing

Each plugin has test cases in `evals/`. They run with and without the plugin; these are real, billed model runs:

```bash
claude plugin eval ./plugins/ui-text-density --allow-tools Write,Edit,Bash
claude plugin eval ./plugins/workflow --allow-tools Write,Edit,Bash --scaffold
```

## Updating

After changing a skill, bump `version` in that plugin's `.claude-plugin/plugin.json` so installed copies update.
