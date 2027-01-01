---
name: input-validation-design
description: Designs validation rules for forms, APIs and imported files, and separates validation from output escaping. Use when someone asks how to validate user input or handle unexpected data safely.
---

# Input validation design

Accept data with a clear meaning, reject the rest and treat it safely wherever it is used.

## Steps

1. List each field, where it comes from and how it will be used.
2. Define its rule: type, length, range, format, allowed values and whether it is required.
3. Add rules that involve several fields, such as an end date after the start date.
4. Place the check on the server at the point of entry. Browser checks are only for convenience.
5. Write the schema with the project's existing validation library, and add tests.

## Principles

- Describe what is allowed instead of listing dangerous text.
- Convert to a proper type once, then pass that value on.
- Normalise before checking, for example Unicode text or a file path.
- Reject unknown fields when they could change something important.
- Limit length and nesting before doing expensive work.
- Avoid regular expressions that can become extremely slow with long input.

## Validation is not escaping

Valid text can still be dangerous in the wrong place. Someone's surname may contain an apostrophe. Use parameterised queries for databases, contextual escaping for web pages and argument lists for commands.

## Real-world fields

- **Names:** allow accents, spaces, hyphens and single names.
- **Email:** check the basic form, then send a confirmation.
- **Phone:** keep the country code and use a dedicated library.
- **Money:** store whole minor units or decimals, never floating-point numbers.

## Result

Give a table of rules, the code, tests for valid and invalid limits, and helpful error messages that do not repeat sensitive values.
