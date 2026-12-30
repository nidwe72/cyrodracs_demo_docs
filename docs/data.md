---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/persistence/AppConfigObjectEntity.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
  cyrodracs_demo:
    - db/demo-db.sh
    - db/demo.sql
    - dev-app.sh
    - tools/make-pictures.py
    - src/main/java/demo/web/PictureConfig.java
verified:
  cyrodracs: 3b3d598
  cyrodracs_demo: 9b224ce
---

# The database dump

The demo's database is not versioned as a file; its text dump
`cyrodracs_demo/db/demo.sql` is. It holds the schema, the configuration,
the hand-written example data and the migration ledger. The demo has no
migration scripts of its own (no `A` folder): its schema and configuration
are the dump.

## What the dump holds

- **Schema:** the ten entity tables (see {doc}`model`) with the unique
  indexes of their unique rules, the framework's tables and the
  configuration types.
- **Configuration:** 12 forms, 22 entity providers, 13 renderers, 32
  expressions, and the menu: a welcome page with a short tour for
  administrators, the limits page (see {doc}`limits`), the groups
  **Contacts** and **Events**, each with its filter examples, and
  **Master data**; 21 lists and 4 static pages in all. Every place draws
  a renderer by its tree (phase 1b-8). Six renderers still have a template
  and the same text as a tree of pieces beside it (converted; the first
  change in the tree deletes the template). The others are trees only:
  the list widgets `eventWithOrganiser` (the registrations list's event
  with an event icon and the price kind as a badge), `contactKindBadge`
  and `contactActiveDot` (the contact list's kind as a badge and active
  as a green or grey dot, drawing the row itself) and `employmentPeriod`
  (the employment list's period, from–to, an open end reads "today"); and
  three for the
  renderer playground: `contactCard` (a contact card with an icon chosen
  by Java code, the expression `contactKindIcon`, a titled card
  "Organisation" with label–value rows, the tags as chips and a warning
  "No address yet"), its item renderer `contactTagChip` (a tag as a chip)
  and `eventWithOrganiserGroup` (an event with an open card "Organiser" and
  a warning "No date yet"). A list or a select draws them like any
  renderer. The form `contactOverviewForm` (list **Contact overview**)
  holds renderer pieces itself: an Alert on `note`, a Badge on `kind`, a
  StatusDot on `active` ("active" / "inactive"), a Chip on
  `nationality.name`, a Group card with the name, and one input field,
  `website`. The wizard form `newEventWizard` (phase 3-11) asks for a new
  event in three steps (series and year; date, times and venue; capacity,
  price and description; the Inputs are copies of `eventForm`'s with their
  rules) and opens `eventForm` after Finish; the list **Events** opens it
  for "+ Add" (its `addFormRef`), a row still opens in `eventForm`.
  `eventForm` has the form title "Event" (a FormTitle with a Literal; the
  web app does not draw a form's title yet) and
  shows year and date, start and end in two columns: a Box `when_grid`
  with a GridLayout of 2 columns (one column on a narrow screen, the
  default of `columnsWhenCompact`).
  `contactForm`'s Details tab starts with the contact's picture, an Image
  piece `avatar` on `picture` (96 px, a circle; nothing for a contact
  without a picture), and edits the address in the input field
  **Picture URL**.
- **Pictures:** six contacts (1, 7, 9, 11, 12, 13) have a picture, the
  relative path `/pictures/contact-<id>.png` in `CONTACT.picture`. The
  files are generated placeholders, not photos: the initials in white on
  a coloured square, 192 × 192 px, under 1.1 KB each, written by
  `cyrodracs_demo/tools/make-pictures.py` into
  `src/main/resources/static/pictures/`. The demo backend serves them
  under `/pictures/` (Spring Boot's static files, open to every origin
  like `/graphql`, `demo.web.PictureConfig`); the web app loads a relative
  path from the backend, not from its own server.
- **Seed**, written by hand: all 249 ISO countries, 10 organisations and 30
  persons, 45 addresses, 30 phone numbers, 6 tags, 25 employments, 4 event
  series with 8 events and 40 registrations.

The header comment of the dump names the `sqlite3` version it was made
with and lists the facts of the seed the tests rely on (ids, counts,
special names such as "Berger & Söhne" and "O'Neill, Seán", the delete
guard on Austria). Keep it up to date with every change of the dump.

## `db/demo-db.sh`

```bash
cyrodracs_demo/db/demo-db.sh build <db>     # a new database from the dump
cyrodracs_demo/db/demo-db.sh dump <db>      # write the dump back from <db>
cyrodracs_demo/db/demo-db.sh add-column     # new entities or attributes into the dump
```

- `build <db>` reads the dump into a new file and then applies the
  framework's migration scripts that are newer than the dump (the
  framework's runner `cyrodracs/tools/apply-migrations.sh`, backups into a
  temporary folder). The dev database:
  `db/demo-db.sh build ../cyrodracs_db/demo.db`, or `dev-app.sh reset`.
- `dump <db>` writes the dump back after a change made through the app and
  keeps its header. It leaves out the rows of the configuration editor's
  sessions (its session copies and undo logs, framework script `V0074`;
  their tables stay, `SessionDataNotDumpedTest` checks it). It refuses test rows (ids from 100000) and a `sqlite3`
  version other than the pinned one, because the dump format changes
  between versions. Commit `db/demo.sql` afterwards; `dev-app.sh dump` does
  the same for the dev database.
- The dump is the backup: `photracs/tools/backup.sh` does not cover the
  demo databases, and `dev-app.sh reset` simply builds the dev database
  again.

## A new entity or attribute

The dump is the schema, so a new entity class or a new attribute needs its
table or column in the dump. `db/demo-db.sh add-column` does the routine
case:

1. It installs the framework (`tools/ensure-framework.sh`) and builds the
   demo jar.
2. It builds a temporary database from the dump and starts the backend on
   it once with `ddl-auto=update`: Hibernate adds the new tables and
   columns.
3. It adds the unique indexes of the entities' `@UniqueConstraint`
   annotations that are still missing (Hibernate's update does not create
   them in SQLite). Every constraint needs a `name` and its
   `columnNames` must be the physical column names (explicit
   `@Column(name = …)` / `@JoinColumn(name = …)` or the default names).
   A unique `@Index` (the registration's rule) is not added by this step;
   the dump already holds its index.
4. It dumps the temporary database to `db/demo.sql.new` and shows the
   difference to `db/demo.sql`. Keep it (`--keep`, or "y" on a terminal)
   or drop it (`--drop`); without either, `db/demo.sql.new` stays for a
   look.

It never renames or removes a column: that, and values for existing rows,
stay hand edits of the dump. Update the header comment of the dump, then
`dev-app.sh reset` so the dev database gets the new schema.

## A new framework migration script

A new framework `V` script reaches every demo database by itself, because
`db/demo-db.sh build` applies the `V` scripts newer than the dump's ledger.
To keep the dump current, write it back once the script is in:
`db/demo-db.sh build` into a scratch file, `db/demo-db.sh dump` from it,
commit `db/demo.sql`. The framework gate (`cyrodracs/tools/gate.sh`, step
"demo dump ledger") warns when the dump's ledger lacks a `V` script the
framework has: a note, red only with an explicit `--strict`.

## The order of configuration rows

The framework builds the configuration tree from `app_config_object` and
reads the rows below one parent in their stored order: by the column
`position` first, rows without a position after those with one, and by id
within each of the two. The elements of a form (in its content slot
`<form>_content`, since the framework's script `V0073`), the columns of a
table, the entries of the menu and the pieces of a renderer show in that order.

Only rows that are members of a list (their type is a collection, such as a
form's elements or a renderer's search fields and pieces) carry a position:
1, 2, 3 … per parent, one numbering over all such rows of that parent.
Single values (a label, a binding, a template) and the root leave it empty.
The framework's script `V0069` gave the existing rows their positions in id
order, so the order did not change.

A row added through the Config editor of the app goes to the end of its
list: it gets the next position, and rows of that parent without a position
get theirs first, so nothing that was shown moves. The editor cannot move a
row yet. To put a new element in the middle of a form (such as the
contact's `birthDate` after `lastName`), give it the position after the
row it follows and shift the positions behind it by one; the ids need not
change. A row a script writes without a position stays behind the
positioned ones. Check the result with `SliceConfigurationTests` (forms,
providers, renderers and menu in their order).
