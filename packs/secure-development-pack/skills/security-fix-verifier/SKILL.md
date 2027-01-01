---
name: security-fix-verifier
description: Checks that a security fix removes the root cause, covers similar places and does not break normal use. Use when a vulnerability has been patched and someone asks whether the fix is complete.
---

# Security fix verifier

Test the fix as a claim that could be wrong.

## Steps

1. Write down the original problem: where the data enters, where it causes harm and which rule was broken.
2. Read the whole change and the code around it, not only the edited lines.
3. Confirm that the regression test fails with the old code and passes with the new one. Use a separate local copy.
4. Ask whether the fix deals with the cause or blocks only one example.
5. Search for the same pattern elsewhere, including older API versions, background jobs and mobile endpoints.
6. Test ordinary use, limits and errors.

## Signs of an incomplete fix

- It blocks particular words or characters.
- It works only in the browser.
- It checks a value and then uses a different one.
- It fixes reading but not editing, deleting or exporting.
- It trusts a value that the user can still change.
- It hides the error while the action still happens.

## After the code

Check whether the fix is deployed everywhere, whether existing data needs repair, whether keys must be replaced and whether logs should be reviewed for past use.

## Result

Choose **verified**, **partly fixed** or **not verified**. Give the evidence, remaining cases and the tests that were run.

## Rules

- Do not write "verified" if nothing could be executed. Say that it was a code review only.
- Use the least harmful test that demonstrates the rule, and never use production.
- Keep public details limited until users have had a chance to update.
