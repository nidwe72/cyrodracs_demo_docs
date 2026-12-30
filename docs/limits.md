---
covers:
  cyrodracs_demo:
    - db/demo.sql
    - src/test/java/demo/SeedTests.java
    - src/test/java/sciens/cyrodracs/appconfig/UniqueConstraintSaveTest.java
    - src/test/java/sciens/cyrodracs/appconfig/LabelRenderingTest.java
verified:
  cyrodracs_demo: 9b224ce
---

# Known limits

The demo shows what the framework can do, and also where it stops today.
Its menu has a page "What the framework does not do (yet)" (code `limits`)
that lists the known gaps; the text lives in the dump `db/demo.sql`, and
`SeedTests` checks that it holds 9 numbered gaps (1 to 17 without 1, 2,
5, 7, 11, 13, 15 and 16; 18 and 19 are closed too).
This page repeats the list.
Tests that pin a gap say so ("pins gap N"), so they fail, and explain
themselves, once it is fixed.

<!-- gap 1 is closed; the numbers stay -->

<!-- gap 2 is closed; the numbers stay -->
3. Multiple selections (MULTI_SELECT, CHECKBOX_GROUP) have no options and cannot bind to a collection.
4. The date range picker binds to one text field, not to a from and a to attribute.

<!-- gap 5 is closed; the numbers stay -->

6. There is no form page in the menu, and a static page like this one is plain text.

<!-- gap 7 is closed; the numbers stay -->

8. Moments and times with a time zone have no storage rule yet (dates and clock times do).
9. The slider and the rating have fixed ranges (0 to 100, 1 to 5).
10. List filters know no "today": a list cannot show "everything after today".

<!-- gap 11 is closed; the numbers stay -->

12. Delete does not cascade: delete children before their parent. A record that others still use cannot be deleted (try deleting Austria).

<!-- gap 13 is closed; the numbers stay -->

14. Some old configuration types are left over in older databases (not in this demo).

<!-- gap 15 is closed; the numbers stay -->

<!-- gap 16 is closed; the numbers stay -->

17. The framework does not stop records from pointing at each other in a circle (their labels still show); the demo forbids such circles with a rule (an organisation cannot be part of itself or of its own members).

<!-- gap 18 is closed; the numbers stay -->

<!-- gap 19 is closed; the numbers stay -->

Gaps 1 ("a name with & or ' shows as `&amp;` or `&#39;`") and 13
("templates see only stored attributes") are fixed: every label runs on
the record itself (by its renderer's tree, or its template when it has no
tree), without HTML escaping, so Berger & Söhne shows as it is and a
template may use a method such as a contact's `displayName`; `LabelRenderingTest` shows it in every place a label appears
(see {doc}`tests`). Gap 17 changed with them: a circle no longer breaks
labels, what stays is that the framework does not forbid one.

Gap 2 ("labels on forms are the element codes") is fixed: an input
field has a label of its own, stored with the field, and the form shows
it; a field without one still shows its code. The contact form's field
for the picture's address is labelled Picture URL.

Gaps 5 ("a list value in a filter gives an empty filter") and 15 ("a
framework migration script can wait for an application script the demo
does not have") are fixed: an "is one of" (`IN`) condition takes the list
of its expression (VIP and Press in `FilteredEntitySelectEndToEndTest`),
and a mismatch between a list expression and its operator is a config
warning; the framework's migration runner applies the one script that
waited for photracs' script 0066 without it, so `db/demo-db.sh` needs no
workaround any more (`MigrationsAppliedTest`, see {doc}`tests`).

Gap 11 ("a new form shows no default values and starts every checkbox
unticked") and the second half of gap 9 ("an untouched slider saves 0,
and a rating cannot be cleared") are fixed: a new form starts with the
record's own defaults (the framework's query `dataFormDefaults` reads
them from a fresh entity), so a new contact is active and a new
employment starts at 100 %; a field you do not touch is not sent and
keeps its default, an untouched check box without a default is saved
empty, and a click on the current star clears a rating.
`NewRecordDefaultsTest` and the browser test `FormWidgetsTest` show it
(see {doc}`tests`). The welcome page no longer asks you to tick Active on
a new contact.

Gaps 7 ("decimal numbers lose their scale: 12.50 comes back as 12.5") and
18 ("a unique rule over several columns needs explicit column names") are
fixed: the framework gives a decimal its column's scale when it loads a
record and sends it to the web app as text, so the price of event 2 shows
as 12.50 (`SeedTests`, `SliceConfigurationTests`); the save check maps a
unique rule's columns through the metamodel and also reads unique indexes,
so `EventSeries` has no explicit column names any more and
`Registration`'s rule is a unique index, both still answered with
"Duplicate: …" (`UniqueConstraintSaveTest`, see {doc}`tests`).

Gap 19 ("the menu shows five levels") is fixed: the framework serves the
view tree and each filter also as flat lists, and the web app builds the
trees from them, so the menu, the filter groups and the Admin config tree
show every level; the test list `tLevel5` on level 6 is in the menu
(`AppLoadsTest`, `DeepTreesTest`, see {doc}`tests`).

Gap 16 ("two new records that break a unique rule together are not
caught before the database sees them") is closed: it does not occur.
`UniqueConstraintSaveTest` shows that two pending records of one save that
break a unique rule together are refused (see {doc}`tests`), so phase DF3
took it off the limits page and this page. The other gaps keep their
numbers, so tests and notes that name a gap ("gap 9", "gap 17") stay
right.

The gaps are framework gaps, fixed in the framework after the playground
(the open list in the framework's spec `frameworkSeparation.md`). When one
is fixed, the limits page in the dump and this page change together.
