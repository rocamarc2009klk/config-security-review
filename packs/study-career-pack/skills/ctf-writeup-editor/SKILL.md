---
name: ctf-writeup-editor
description: Turns notes from a finished CTF or practice lab into a clear write-up that explains the reasoning and the defence. Use when someone has solved a challenge and wants to document or publish it.
---

# Ctf writeup editor

Show how the learner thinks, not just the final command.

## Before writing

Ask for the platform, challenge, notes and whether it is still active. Check the platform's rules, because many forbid publishing solutions to active challenges. If it is active, keep the write-up private.

## Structure

1. **Challenge:** name, platform, category and goal
2. **Summary:** the weakness and the idea that solved it
3. **First look:** what was visible and what it suggested
4. **Path:** each attempt, the reason for it and the result
5. **Solution:** the necessary steps
6. **Why it worked:** the concept behind it
7. **Defence:** how the developer could prevent and detect it
8. **Learned:** what they would do faster next time

## Editing

- Keep one or two useful failures. They show real reasoning.
- Explain every command and important option.
- Crop screenshots and include text for important output.
- Replace flags, personal addresses, usernames and session values.
- Keep the learner's voice and level. Ask when a step is missing.

## Check

A reader with the same level should understand why each step follows from the last. Ask the learner to explain any part they copied from another solution, and add the source.

## Result

Give the write-up in Markdown, a two-sentence summary for a portfolio and a list of points to confirm.

## Rules

- Never invent a step or result to fill a gap.
- Do not present someone else's solution as the learner's work.
- Use this only for training platforms. A problem found in a real system needs private, responsible disclosure.
