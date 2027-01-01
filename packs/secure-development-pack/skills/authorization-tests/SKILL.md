---
name: authorization-tests
description: Designs tests that check whether users can reach data or actions that belong to someone else. Use when an app has roles, teams or private records and someone wants to verify its permissions.
---

# Authorization tests

Find access control mistakes by writing down who may do what, then testing it.

## Steps

1. List the roles, including signed-out visitors, and the types of data.
2. Build a matrix from the intended rules. Ask about unclear cells instead of guessing:

   | Action | Visitor | Owner | Other user | Admin |
   | --- | --- | --- | --- | --- |
   | Read invoice | No | Yes | No | Yes |
   | Delete invoice | No | No | No | Yes |

3. Find where the code enforces each rule. Hiding a button is not enforcement.
4. Write automated tests in the project's existing test framework. Create two ordinary users, A and B, and make A request B's data.
5. Cover every method and route, not only the page that shows the data.

## Cases people forget

- Lists, search, exports and file downloads
- Changing the owner or role through an extra field
- Items nested under another item
- Background jobs and webhooks
- A user removed from a team who still has an open session
- Bulk actions that mix allowed and forbidden items

## Expected behaviour

Access is denied unless a rule allows it. A denied request changes nothing and reveals nothing. Many apps answer 404 so that they do not confirm that the item exists. Follow the project's convention.

## Rules

- Run tests only in a local or test environment with invented data.
- Test that permitted actions still work, not only that others fail.
- A passing test shows that the tested rule works. List untested cells of the matrix.
