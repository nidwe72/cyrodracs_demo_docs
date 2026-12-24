---
covers:
  cyrodracs_demo:
    - db/demo-db.sh
    - db/demo.sql
    - dev-app.sh
verified:
  cyrodracs_demo: cb605d9
---

# The database dump

The demo's database is not versioned as a file; its text dump
`cyrodracs_demo/db/demo.sql` is. It holds the schema, the configuration,
the hand-written example data and the migration ledger. The demo has no
migration scripts of its own (no `A` folder): its schema and configuration
are the dump.

## What the dump holds

- **Schema:** the ten entity tables (see {doc}`model`) with the unique
  indexes of their `@UniqueConstraint`s, the framework's tables and the
  configuration types.
- **Configuration:** 10 forms, 22 entity providers, 7 renderers, 31
  expressions, and the menu: a welcome page with a short tour for
  administrators, the limits page (see {doc}`limits`), the groups
  **Contacts** and **Events**, each with its filter examples, and
  **Master data**; 20 lists and 4 static pages in all.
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
  keeps its header. It refuses test rows (ids from 100000) and a `sqlite3`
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
   them in SQLite). Every constraint needs a `name` and columns with
   explicit `@Column(name = …)` / `@JoinColumn(name = …)` names.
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

A framework `.py` script needs the number before it in the ledger; when
that number is an application script the demo does not have, `build`
works around it (gap 15 on {doc}`limits`).

## Configuration rows are read in id order

The framework builds the configuration tree from `app_config_object` in id
order: the elements of a form, the columns of a table and the entries of
the menu show in the order of their ids. A new element in the middle of a
form (such as the contact's `birthDate` after `lastName`) therefore needs
the rows after it renumbered, not rows appended at the end. Through the
Config editor of the app this happens by itself; for a change made outside
the app, write the whole tree again with consecutive ids and check the
result with `SliceConfigurationTests` (forms, providers, renderers and
menu in their order).
