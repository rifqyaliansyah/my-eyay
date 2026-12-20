---
name: text-density
description: Controls how much text goes into a web UI and how the copy sounds. Use this skill whenever you build, redesign or edit any website or app screen — pages, forms, dashboards, settings, landing pages, components, HTML/React/Vue/Tailwind/Next.js views — even if the user never mentions "text" or "copy". It asks the user to pick a text level (minimal / medium / rich) and, for marketing pages, a copywriting style, then writes UI text that explains itself without redundant descriptions, label-repeating helper text, or AI clichés. Not for rebuilding a page from a design image or screenshot: there the text is copied from the design (image-to-html).
---

# UI Text Density

AI-generated interfaces tend to over-explain: every section gets a heading plus a description, every input gets helper text that repeats its label, dashboards open with a paragraph saying what the page is for, and the same stock phrases show up everywhere. Users of this skill find that noisy. What they want is an interface where a glance is enough to know what a page is and what an input wants, with text added only where it tells the reader something the screen doesn't already show.

That is the one idea behind everything below: **write text only when it adds information that isn't already visible.**

## Language

Talk to the user, ask your questions, and write the UI copy in the language the user used when invoking the skill (Indonesian request → Indonesian questions and Indonesian UI text; English → English). The one exception: when editing an existing site whose copy is already in another language, keep the site's language for the UI text and say so in one line.

## When not to use it

When the user gives a design image, screenshot or mockup to reproduce, the text on the page is already decided: copy it exactly and don't ask about text level or style. Use this skill there only if the user asks to change the design's text.

## Step 1 — Ask before writing

Before you write or rewrite any UI, ask the user which text level they want. The user prefers to choose every time, so ask even when you could guess — unless they already stated the level (and style, if relevant) in their request.

- **Every UI task:** ask for the text level: Minimal, Medium, or Rich (define them briefly in the question, in the user's language, e.g. "Minimal — labels and titles only").
- **Marketing pages only** (landing page, product/promo page, homepage hero, pricing page): also ask for the copywriting style: Professional & formal, Casual & friendly, Persuasive / sales, or Short & punchy. Don't ask about style for forms, dashboards, settings or admin screens — tone matters little there; clarity is what counts.
- **Missing content:** if the page needs real facts you don't have (business name, product, what makes it different, prices, audience), ask for them in the same round instead of inventing generic text. Placeholder facts are worse than asking, because the user then has to hunt them down and replace them.

Ask everything in one round. If a question tool such as AskUserQuestion is available, use it with the options as choices; otherwise ask in plain text. Then build.

## Step 2 — Apply the text level

### Minimal
Labels and titles only.
- Forms: a label per field. Placeholder only to show a format (`08xx-xxxx-xxxx`, `name@company.com`), never to repeat the label. No helper text. Error messages still appear — short.
- Dashboards/app pages: page title only, no intro sentence. Stat cards show label + number.
- Marketing: headline + call to action; feature items as titles only.

### Medium
Minimal, plus helper text **only where something could confuse**.
- Forms: helper text on fields with rules or non-obvious consequences ("Min. 8 characters, include a number", "Admins can delete data"). Plain fields like Name or Email stay bare.
- Dashboards: one line under the title only if the title doesn't make the page's purpose clear. Stat cards may add a short line that carries new information (a change vs. last period, an overdue count) — never a definition of the metric.
- Marketing: headline + one supporting line + CTA; features get title + one short line.

### Rich
Explanations in most places, for sales landing pages or non-technical users — but still nothing that repeats what's visible.
- Forms: a short line on what the form does (e.g. what happens after submitting); helper text on most fields saying why it's needed or how it's used ("Verification codes are sent here by SMS"), not what to type.
- Dashboards: subtitle with scope/freshness ("Last 30 days · updated 5 min ago"), cards with comparison or the reason behind a number.
- Marketing: headline, supporting line, short paragraph, features with descriptions, plus one section with a different structure (a big number, a quote, an image).

For concrete before/after examples of all levels — a form, a dashboard and a landing page — read `references/examples.md` before writing your first screen. They're the benchmark the user approved.

## Rules for every level

1. **Never repeat the label or title.** No "Enter your email" under an "Email" label, no "This page shows your orders" under "Orders", no "The table above lists…" captions.
2. **Buttons say what happens.** Verb + object: "Save changes", "Add user", "Send invoice" — not "Submit", "OK", "Click here", "Learn more here".
3. **Error messages say what's wrong and how to fix it.** "Email format is wrong, e.g. name@company.com" — not "An error occurred. Please try again."
4. **No clichés.** Cut phrases that could sit on any website: "Best solution for your needs", "Take your X to the next level", "Manage your data easily and efficiently", "Welcome to the dashboard!", "Why choose us?", "We are committed to quality", "Seamless", "Unlock", "Empower". Indonesian equivalents too: "Solusi terbaik untuk Anda", "Tingkatkan bisnis Anda ke level berikutnya", "Kelola data Anda dengan mudah", "Selamat datang di dashboard", "Mengapa memilih kami?", "Kami berkomitmen…". Replace them with a specific fact about this product, or with nothing.
5. **Vary section structure on marketing pages.** Don't give every section the heading + description + three cards pattern. Mix in a section that's just a large number, an image with a caption, a single quote, or a list without a heading.
6. **Don't invent facts.** Numbers, testimonials, prices and claims come from the user. If you must show sample content to make a layout work, make it obviously sample (or ask first — see Step 1).

## Copywriting styles (marketing pages)

The level decides how *much* text; the style decides how it *sounds*. Same facts, different voice:

- **Professional & formal** — complete sentences, polite address ("Anda" / "you" formal), no slang. "Roasted coffee beans, shipped the same day."
- **Casual & friendly** — conversational, "kamu" in Indonesian, light contractions. "Your coffee was roasted this morning."
- **Persuasive / sales** — leads with the benefit or a contrast, concrete proof, clear CTA ("Order now"). "Taste the difference of 2-day-old coffee."
- **Short & punchy** — fragments, few words, no filler. "Fresh coffee. Roasted today."

## Editing an existing UI

Apply the chosen level to the parts the user asked you to change. If they asked to redo the whole page, apply it to the whole page. Keep the site's real facts and brand terms; remove only redundant or clichéd text. When you cut a notable amount, mention it in one line (e.g. "Removed helper text that repeated the field labels") so the user isn't surprised.

## Check before finishing

Read every visible string you wrote and ask: would the user lose any information if this were deleted? If not, delete it. Then confirm buttons are verb + object, errors explain the fix, no cliché from rule 4 survived, and (marketing pages) not every section shares the same structure.
