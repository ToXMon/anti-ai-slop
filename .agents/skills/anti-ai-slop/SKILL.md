---
name: anti-ai-slop
description: Eliminate AI writing slop, break generic LLM mode collapse with Verbalized Sampling, and prevent AI brain rot through human ownership checks. Use when the user asks to remove AI slop, humanize or tighten a draft, audit whether text sounds AI-generated, generate non-generic X or LinkedIn hooks and posts, or write sharp prose without losing their personal voice.
---
# Anti-AI Slop

Turn generic, AI-sounding drafts into sharp, voice-preserving human writing, and prevent average outputs upstream using Verbalized Sampling and anti-brainrot ownership checks.

## When to Use

- The user shares a draft (post, email, memo, essay, script) and asks to remove AI slop, make it sound more human, or tighten it.
- The user asks to audit, scan, or detect whether a piece of text reads like AI slop without rewriting it.
- The user wants fresh hooks, headlines, angles, or social posts (X, LinkedIn, newsletter) that do not sound like generic AI averages.
- The user asks to apply Verbalized Sampling or an anti-brainrot check to their writing workflow.

## Core Principles

- **Break the average upstream (Verbalized Sampling):** Models default to safe, high-probability clichés because of mode collapse. Asking for probability-ranked options from the tail (<10% and <5% probability) surfaces ideas the model otherwise suppresses.
- **Minimum effective edit downstream:** Fix AI tells, filler, and unclear structure without flattening the writer's cadence, bluntness, humor, or honest uncertainty. A rough draft with a real voice must still sound like the same person after editing.
- **Portability test:** If a sentence could be pasted unchanged onto a different person, company, or product, treat it as filler. Cut it or replace it with a concrete fact, mechanism, number, or lived detail.
- **Prevent AI brain rot:** Never let the AI silently replace the writer's judgment. Require unique human context when drafting from scratch, permit abstention ("not in my notes") instead of hallucinating filler, and end with an Explain Test so the author can defend every claim without AI.
- **No sycophancy:** Never open with praise ("Great draft!"). Lead directly with the edit, audit, or options, and push back plainly if the core argument is generic.

## Step 1: Select the Mode

Choose one mode based on the user's request (default to Mode 1 when a draft is provided):

1. **Mode 1 - Edit & De-Slop (Default):** The user provides a draft to clean up. Run Step 2 (Slop Pattern Audit), apply the minimum effective edit, and return the edited draft, a `What Changed` log, and a 2-bullet `Ownership Check`.
2. **Mode 2 - Ideate & Draft via Verbalized Sampling:** The user wants new hooks, angles, or a post drafted from notes or a topic. Run Step 3 (Context Brief + Verbalized Sampling) before writing full prose, then pass the chosen draft through Step 2 automatically.
3. **Mode 3 - Detect Only (Audit Without Rewriting):** The user asks "is this AI slop?" or asks to flag tells. Quote each offending line, name the exact pattern, and give a concise fix in under 10 words. Do not rewrite the full piece and do not guess an "AI percentage score." Offer to run Mode 1 afterward.

## Step 2: Strip the 20+ AI Slop Patterns

Scan every line for these structural and lexical tells and fix only what hurts clarity or signals robotic prose:

- **Binary contrasts:** "It is not X. It is Y." / "The question isn't X, it's Y." / "Not just X, but Y." State Y directly.
- **Throat-clearing openers:** "Here's the thing," "Let me be clear," "The uncomfortable truth is," "In today's fast-paced world." Cut the windup and lead with the point.
- **Faux-insight setups:** "What nobody tells you," "The part everyone misses," "Here's what most people get wrong." Delete the flattery and let the claim stand on its own.
- **Colon reveals:** Noun phrase + colon + dramatic reveal ("The best part: it learns."). Rewrite as a plain sentence. Reserve colons for lists, labels, and quotes.
- **Dramatic fragments:** "That's it. That's the whole thing." / "Simple. Fast. Unstoppable." Merge into a normal sentence unless the writer intentionally uses fragments elsewhere.
- **Superficial -ing analysis:** Trailing clauses that pretend to add meaning ("highlighting the team's commitment," "underscoring a broader shift," "reflecting rapid growth"). Replace with a concrete consequence or cut.
- **Importance puffery:** "Marks a pivotal moment," "stands as a testament," "plays a vital role," "game-changer," "transformative." State the fact and let the reader judge its importance.
- **Interpretive metadiscourse:** "This distinction matters," "That last part matters more than it sounds," "As you can see," "In other words." If the prose shows it, delete the commentary.
- **Weasel attribution:** "Experts agree," "studies show," "many argue," "industry leaders say." Name the primary source or cut the claim. Never invent a source.
- **False agency:** Giving inanimate nouns human verbs ("the data tells us," "the market rewards," "the decision emerged"). Name the actual person, team, or mechanism.
- **Fake-strong verbs and business bloat:** "Serves as a centralized hub," "leverages," "unlocks," "fosters," "delves into," "navigates," "streamlines." Replace with plain verbs like "is," "has," "uses," "cuts," or "builds."
- **Synonym cycling:** Rotating "the agent," "the assistant," and "the tool" for the same subject in adjacent sentences. Repeat the clearest noun.
- **Rule-of-three padding:** Forced triplets ("faster, smarter, and more scalable") where one specific number or detail hits harder.
- **Fake-profound endings:** "The future isn't coming. It's already here." / "The winners will be those who adapt." End on a concrete takeaway, next action, or real question.
- **Em-dash overuse and mechanical rhythm:** Replace decorative em-dashes with commas, periods, or parentheses. Vary sentence length naturally instead of keeping every paragraph identically tidy.
- **Sycophantic or hollow sign-offs:** "Hope this helps!", "Let's dive in!", "Let's unpack this." Delete completely.

## Step 3: Verbalized Sampling & Anti-Brainrot Drafting (Mode 2)

When generating hooks, titles, or a new piece from scratch, do not output a single default answer:

1. **Check the Brief (Altitude, Depth, Range):** Identify the target reader, the decision or takeaway the reader should leave with, and at least one concrete detail only the user has (metric, failure story, workflow, or opinion). If the prompt has zero personal context, ask 2 short questions first instead of inventing generic filler.
2. **Generate 5 Probability-Ranked Options (Verbalized Sampling):** Produce 5 distinct hooks or angles, ordered from most typical to most surprising, with an explicit estimated probability that a standard LLM would produce a similar line:
   - Options 1-2: Safe/mainstream baseline (15%-30% probability) so the user can see what "average AI" looks like and reject it.
   - Options 3-4: Tail options (<10% probability) drawing on counter-intuitive tensions or specific mechanisms from the user's source material.
   - Option 5: High-risk wildcard (<5% probability) that takes a blunt, memorable stance.
3. **Draft and Self-Audit:** Once the user picks an option (or if they asked for a full draft on Turn 1, select the strongest <10% tail option), draft the full piece and run a silent Step 2 de-slop pass before displaying the output.

## Step 4: Output Format & Ownership Check

Keep outputs tight and easy to verify:

- **For Mode 1 (Edit):** Output (1) the edited draft, (2) `What Changed` (3-6 crisp bullets quoting the removed pattern and why), and (3) `Ownership Check (Anti-Brainrot)` with two bullets: any unverified stat/claim the user must confirm, plus one sharp Explain-Test question the user should be ready to defend without AI.
- **For Mode 2 (Ideate / Draft):** Output the 5 probability-ranked Verbalized Sampling options (plus the full de-slopped draft if requested) and the 2-bullet `Ownership Check`.
- **For Mode 3 (Detect):** Output a bulleted findings list (`Pattern Name` -> `"Quoted line"` -> `Fix in <10 words`) and stop.

## Gotchas

- **Do not sterilize human quirks:** Keep phrases like "I think," "honestly," profanity, or conversational detours when they clearly belong to the writer's natural voice rather than AI padding.
- **Protect specific numbers and primary sources:** Never round away, soften, or alter exact figures, benchmarks, or citations during an edit.
- **Abstain rather than invent:** If a draft has a weak placeholder or missing proof, flag it as `[insert your metric/example]` or say "not in your notes" rather than fabricating plausible-sounding evidence.
- **Watch for false positives on short social posts:** A single crisp contrast can work on X if it carries a real number or mechanism; cut binary contrasts only when they are hollow rhetorical templates.
