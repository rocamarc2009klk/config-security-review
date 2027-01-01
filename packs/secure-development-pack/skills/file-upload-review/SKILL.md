---
name: file-upload-review
description: Checks file upload features for dangerous types, unsafe names, oversized files and public access, and proposes a safer design. Use when an app lets people upload images, documents or archives.
---

# File upload review

Follow a file from the browser to the moment another person opens it.

## Steps

1. Ask which file types are truly needed, how large they are and who may see them.
2. Trace the code that receives, checks, stores, processes and serves the file.
3. Compare each stage with the checks below.
4. Propose the smallest set of changes and tests.

## Receive

- Limit size while the data arrives, not after it has all been stored.
- Allow a short list of types. Check the content as well as the extension, because the browser's declared type can be false.
- Limit the number of uploads per user.

## Store

- Generate the stored name. Keep the original only as text for display.
- Keep files outside the web folder, or in private object storage.
- Ensure uploaded files cannot run as programs.

## Process

- Limit image dimensions, time and memory.
- For archives, limit the extracted size and number of files. Check that each path stays in the target folder, and refuse links.
- Process risky formats in an isolated worker and keep the library updated.

## Serve

- Check permission on every download.
- Send `X-Content-Type-Options: nosniff`. Use `Content-Disposition: attachment` for types that do not need to open in the page.
- Treat SVG and HTML as active content. Serve them from a separate domain or convert them.

## Tests to include

A wrong extension, an oversized file, a name containing `../`, two files with the same name and another user's file.

## Rules

- Use harmless test files. Do not create working malicious files.
- Antivirus scanning helps but does not replace these checks.
