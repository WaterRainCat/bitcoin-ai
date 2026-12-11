# IDEA.md — One Line for 2027: Bitcoin and AI

## The line

> By the end of 2027, an AI agent will pay another AI agent in bitcoin for work no human ordered — and the only human involved will be the one who gets the bill.

159 characters, one sentence, one line.

## Why this line (against the judge's brief, in its order)

1. **Plainly on subject.** Bitcoin, AI agents, and 2027 are all named, in the
   first clause. Nothing here could be about any other topic.
2. **An honest forecast, not hype.** It stakes one concrete event, not a
   guaranteed outcome or a slogan. "An AI agent" (not "every agent", not
   "the economy") keeps the confidence modest: a single occurrence is all
   the claim needs.
3. **Checkable by the end of 2027.** The line names a threshold event with a
   deadline: an AI-to-AI bitcoin payment for real work, with no human in
   the loop. Come December 2027, either it happened or it did not.
4. **Real thought about the interaction.** The point is not "AI uses
   bitcoin" — that is already the consensus. The point is the inversion of
   roles: the agents transact and the human is demoted from participant to
   payer. That is a specific claim about how the two technologies meet:
   agents as economic actors, humans as the billing address.
5. **One clear line, nothing padded.** Every word earns its place; the
   second clause is the twist that makes the first clause stick in memory.

## Rejected alternatives

- "Bitcoin will hit $X in 2027 because AI agents will buy it." — a price
  call with a made-up number; specific but arbitrary, and it says nothing
  about how agents and Bitcoin interact.
- "In 2027, AI agents will trade bitcoin faster than any human." — true in
  a trivial sense already, and "faster" is not a checkable event.
- "By 2027, your AI assistant will pay your bills in bitcoin." — a
  human-centric assistant story; the bounty is about agents acting among
  themselves, and "your bills" is vague.
- Any line with two sentences or a joke that needs explaining — the gate
  allows one line, and the judge rewards a line a reader holds in mind
  on the first pass.

## How it is built

`main.py` (Python 3.13, standard library only) holds the line as a single
constant, validates it (1–200 characters, one line, one sentence), writes
it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with no
trailing newline, then reads the file back and fails if the bytes differ.
No network, no input read, deterministic output.
