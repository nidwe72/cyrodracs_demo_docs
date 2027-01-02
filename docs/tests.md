---
covers:
  cyrodracs_demo:
    - pom.xml
    - src/test/java/demo
    - src/test/java/sciens
    - src/test/resources/test-config.sql
    - ui-tests/pom.xml
    - ui-tests/run.sh
    - ui-tests/src/test/java/demo/tests/ui
verified:
  cyrodracs_demo: 828bb97
---

# Tests

The demo has three kinds of tests: its own tests of its rules and its seed
(package `demo`), the framework's own Spring tests on the demo's model
(packages `sciens.cyrodracs…`), both run by `./mvnw test`, and the browser
tests in `ui-tests/`, a Maven project of their own.

```bash
cyrodracs_demo/tools/ensure-framework.sh && (cd cyrodracs_demo && ./mvnw test)
cyrodracs_demo/ui-tests/run.sh
```

The framework gate `cyrodracs/tools/gate.sh` runs both on every change of
the framework, the browser tests only in `full` (framework docs, Developer
Guide, "Testing", "The small framework gate").

## The test database

The demo's tests build their own database from the dump into a temporary
folder before any Spring context starts: the framework's test listener
`TestDatabaseSession` from `cyrodracs-test-support`, registered in
`src/test/resources/META-INF/services/`, runs the command that `pom.xml`
gives it in the surefire setting `test.db.build`
(`db/demo-db.sh build {db}`). So the tests never touch the dev database.

## The demo's own tests and the test-only configuration

The demo's own tests in the package `demo` start `demo.DemoApplication`:
`DemoApplicationTests` (the framework switched on, the unique indexes,
dates stored as ISO text), `SliceConfigurationTests` (no configuration
issues (since the places draw the trees, no `NOT_DRAWN_YET`
warnings either), every expression compiles, every list, form and table opens (a
new record of every form loads its defaults first), the
validity rules give their messages, a new record of every form saves),
`SeedTests` (the seed's rows per list, the delete guard on Austria, the
seed read through the entities (event 2's price is 12.50 with its
scale: gap 7, closed in BF5), the welcome and limits texts) and
`TestConfigurationTests` (below) and `DisplayElementsConfigTest` (the
form `contactOverviewForm` of the list **Contact overview**: `note` as an
Alert WARNING, `kind` as a Badge PRIMARY, `active` as a StatusDot SUCCESS
("active" / "inactive"), a Chip on `nationality.name`, `name` as a Group
card, and the editable input field `website`; no issue, a save writes
only `website`, the evaluation fills every piece, and with unsaved form
values the pieces still show the stored record for what the form does not
edit) and `DemoUsesEveryWidgetTest` (below). `SliceConfigurationTests` also has `partOfNoCycle` refuse a circle (A → B → A
and over three steps, in the check and in the save), and `SeedTests`
reads every converted date column of the built database (found through
the entities' `@Convert`) and requires the converter's ISO text, a
date-time always with `T`. A test that pins a known bug says so in its
name or comment ("pins gap N"), so it explains itself when
the bug is fixed.

`DemoUsesEveryWidgetTest` keeps the demo using every widget: every kind
of the framework's configuration model (the renderer pieces, layouts and
slots, and the form kinds) has at least one row in the test database (a
fresh build of the dump plus the test-only configuration). A layout that
is only a default has no row and does not count. A kind without a row
must be on the test's list `NOT_USED_YET` with the step that gives it its
first real place; an entry whose kind has rows by now fails too, so the
list only shrinks. Today the list holds only ContextBinding (no source
does anything with one yet); Image left it with the contact's picture,
GridLayout and FormTitle with `eventForm`'s title and its date and time
fields in two columns. The
slots the framework fills, FormMessage and FormActions, never have a row
and are left out, with the reason in the test. The test prints the kinds
with their row counts.

Since the framework's script `V0073` the demo's forms are stored as
trees (each with a content slot that holds its fields and tables).
`FormsLoadAsBeforeTest` checks that they load as the flat forms did
before: the element lists of all 18 forms the goldens know (104
elements, the dump plus the test-only configuration; the five display
elements of `contactOverviewForm` are renderer pieces since the
framework's script `V0076`; the later test forms `tActions`,
`tTableSlots`, `tPhones`, `tFormRefs` and `tContactWizard` and the
demo's wizard form `newEventWizard` are left out, and so are the table flags `allowEdit` and
`allowDelete` and the FormRef link of a derived element that came after the goldens; since
`contactForm.phones` became a FormRef, so its four columns and its Editable row left the goldens, and since
`contactForm` got the input field `picture`, both changed by hand on purpose)
are compared field by field, node ids included, with the file `src/test/resources/form-structure-goldens.txt`,
taken by the old hand-written builder on the flat database (on a flat
database the test still compares old and new builder directly).
`FormStatesAsBeforeTest` does the same for what a form shows: every form
evaluated for every record of its entity, open and with all fields
locked, against `form-states-goldens.txt` (the states of the input fields
and tables; the pieces' answers are left out there, and so are the test
forms written after the goldens).
`DisplayPiecesAsBeforeTest` checks the pieces of `contactOverviewForm`:
what each shows for every contact (label, text, tone, whether anything is
drawn), read from the evaluation's filled trees, equals what the old
display elements showed, against `display-pieces-goldens.txt`.
`PicturesTest` checks the contacts' pictures: the six paths in
`CONTACT.picture` and their files (each under 4 KB), the backend serving
`/pictures/contact-11.png` as a PNG open to the web app's origin (a
missing file gives 404), `contactForm`'s Image `avatar` filled by the
evaluation with the checked URL, size, shape and fit (hidden for a
contact without a picture; an `http:` address keeps its node without a
URL, so the web app draws the placeholder), and an Image standing where
display pieces stand: in a Step's content, inside a Group moved from one
step to another, never directly in a Wizard (through GraphQL, the edit
session restored afterwards).
`FormContainersTest` wraps `website` in a Group with a path rule (rows
removed afterwards): the Group holds the field, the evaluation answers
its visibility by its code and again on a change of a field in its
reload entries, and a hidden Group saves the field empty. `FormEditingInTheSlotTest`
checks that an Input or Table added under a form goes into its content
slot (created for a new form), that a copied form renames its slot and
that renames and deletes reach the reload entries of tables and Groups too.
`FormTreeTransportTest` compares every form's tree (`dataForms.tree`) with
the server's element index and checks that the flat list
`dataForms.elements` is gone.

Where no form of the demo fits a test case, the test uses a form of the
**test-only configuration** `src/test/resources/test-config.sql`:
`TestDatabaseSession` applies it to the test database after building it
from the dump (surefire setting `test.config.sql`); it is never in the
dump or the dev database. Its rows have ids from 100000 (the script
deletes that range first and checks its row count at the end), its codes
start with `t` and a capital letter (`tFields`, `tSearch`, `tValidity`,
…), and its lists sit under the menu group **Framework tests**, last in
the menu. Every expression body is one line, because the listener splits
the script at lines ending in `;`. Its two renderers `tLabel` and `tBareCountryCaption`
are trees of pieces (the rows the script `V0071` once wrote for their
templates, with a `position` each); a third, `tAddressTable`, shows a contact's addresses
as an Each shown as a table. The forms `tPhones` (contactForm's phone
table as it was before its phones became a FormRef) and `tFormRefs` (two FormRefs of
`phoneNumberForm` on one link, one at most 2 and shown with the
newsletter, one at least 1 and shown without it) came with the FormRef,
the wizard form `tContactWizard` (a contact's kind and last name, then a
FormRef of `phoneNumberForm`, at least 1) with the Wizard.
`TestConfigurationTests` checks the
rows: present, every expression compiles, every form and list opens, and
only the config issues they are meant to raise (two, and `TWO_WRITERS`
for `tFormRefs`, whose two FormRefs edit the same link).

## Framework tests in the demo

The demo also runs the framework's own Spring tests, on the demo's model
instead of the camera model. They sit in the packages of the framework
(`sciens.cyrodracs…`) under `src/test/java`, like in photracs, and find
the test-only boot class `sciens.cyrodracs.CyrodracsTestApplication`:
like an application's, it switches the framework on with
`@EnableCyrodracs` and takes the model package `demo.model` from the
setting. In the demo: `AppInfoQueryTest`,
`ExpressionImportsQueryTest`, `SchemaFrameworkOnlyTest`,
`ConfigKindsQueryTest` (the query `configKinds` answers the kind
`EntityRenderer` with its properties and its relation to `SortField`, and
every place says what it holds; it skips itself on a framework that has
no such query),
`EnableCyrodracsAloneTest` (in `sciens.enablecheck`, a boot class outside
both packages), and the framework halves of nine tests that photracs
keeps an app-side guard of (in `photracs.guards`):

| Test | In the demo |
|---|---|
| `EnableCyrodracsTest` | the framework switched on once by the test-only boot class (10 entity types, 3 repositories); which packages get registered |
| `EntityTypeRegistryTest` | the registry on the demo model: the 10 names (the link entity `CONTACT_2_TAG` among them), the name rule, class and name both ways, framework entities left out |
| `EntityTypeNamesQueryTest` | the query `entityTypeNames`: alphabetical, equal to the registry |
| `FrontendOperationsTest` | every GraphQL document of `cyrodracs_frontend` and `cyrodracs_demo_frontend` against the schema |
| `MigrationsAppliedTest` | the ledger of the database built from the dump matches the `V` scripts; the `V` folder rules; the runner without an app folder agrees and refuses a ledger row without a file; the runner applies `V0067` without photracs' script 0066, on old and on new type rows, with the file's sha256 in the ledger |
| `SchemaDriftTest` | every mapped table and column, index and unique constraint is in the dump |
| `SeederTypesMatchSnapshotTest` | the type seeder adds no type to a fresh build of the dump; the type rows the framework's annotated classes describe (metamodel) are in the dump exactly (skipped on a framework release without the metamodel) |
| `StoredExpressionsCompileTest` | every expression of the demo and the test-only configuration compiles (the demo's 24 snippets and 7 classes, the test configuration's 5 and 2); an unknown getter does not; only the intended config issues (the two of the test configuration and its `TWO_WRITERS`; the playground renderers' 27 `NOT_DRAWN_YET` warnings are gone since the places draw the trees; `demo.PlaygroundRenderers` expects 0) |
| `TestDatabaseSessionTest` | the run works on a fresh build of the dump with the test-only configuration; the dump holds no test rows |

Tests written for the demo (no photracs counterpart), on its model and
forms:

| Test | What it checks |
|---|---|
| `DeepTreesTest` | menus and filter groups of any depth (gap 19, closed in BF6): through GraphQL the flat list `viewNodes` holds `tLevel5` on level 6 (its `parentId` chain), a node comes before its children, and the nested `viewTree` still has the same top level; the test provider `tDeepFilter` comes as `filterNodes` six groups deep with its condition, and its list `tDeepFilterList` finds the 27 EU countries |
| `UniqueConstraintSaveTest` | the save refuses a duplicate for each of the four unique rules (event: series and year; event series: organiser and name, without explicit column names; registration: event and attendee, a unique index; contact tag: contact and tag) with the message "Duplicate: an entry with the same … already exists", also for an edit (gap 18, closed in BF5); a record saved with its own values is no duplicate; **pending** rows that break a rule together are refused too: two events of one new series with the same year, two events of the stored series in one year or one in a stored event's year, two registrations of one person for a stored event (the rows are inserted one after the other in the save's transaction, so the check of the second sees the first) and nothing of that save is stored |
| `DateRoundTripTest` | a date, a time and a date-time saved through the form come back in the form, show in the lists and are found by list filters (equal, ranges) as ISO text; the column filter types `DATE` and `DATETIME` |
| `NewRecordDefaultsTest` | a new record keeps the entity's defaults (gap 11, closed in BF4): `dataFormDefaults` gives a new contact `active` true and `newsletter` false, a new employment a workload of 100 and a new registration no rating; a contact saved with only kind, last name and e-mail (what the web app sends when nothing else was touched) is active and not in "Needs attention"; an unticked Active is saved false and the contact needs attention; a field not sent keeps the entity's default |
| `LabelRenderingTest` | one renderer (`tLabel`, its stored tree or one tree of Fields and Literals per case set in memory) gives the same text in all six places a label appears: the list column (`tLabelList`), the table column (form `tLabels`), the select and its shown value, the column picker and a pending table row; Berger & Söhne and O'Neill Consulting show without HTML escaping, the stored tree hides the star for `newsletter` false, a method of the entity (`displayName`) and `id` work, two organisations that are part of each other (written directly, the rule `partOfNoCycle` would refuse it; rolled back) show their labels; a null value renders as empty text in every place, also behind a null reference (BF1b) |
| `ConfigIssueCodesTest` | the config issue codes no other test names: a broken row each for `ORPHAN_ROW`, `WRONG_PARENT_TYPE`, `SEVERAL_ROOTS`, `INCOMPLETE_VALIDITY_RULE` is reported and the configuration still loads; a row whose type id names no type is reported exactly once as `MISSING_TYPE` (also under a form) and the configuration still loads; the config editor neither changes nor copies such a row, its type number stays |
| `TypeRowMismatchTest` | a type row of an annotated class (`EntityRendererSearchField`) that differs from its annotations is the issue `TYPE_ROW_MISMATCH` and the configuration still loads; the row is put back (skipped on a framework release without the metamodel) |
| `RendererRefTest` | renderer trees built by hand reuse the dump's renderer `contactName` through a `Ref` (a piece that draws a related record with another renderer): `name (Ref organiser)` on series and `series.name · year (Ref series.organiser)` on events give for all 4 series and all 8 events exactly the text of the stored tree of `seriesCaption` and of a tree with the same words and a Field `series.organiser.name` instead of the Ref; a chain of two Refs reads "Summer party (Berger & Söhne) · 2025"; `contactWithParent`, which refers to itself through `partOf`, gives "Chess Club Graz (Austrian Chess Federation)" and is the only `REF_CYCLE` the checker reports; every renderer over all its records, and the events again as unloaded references, run no SQL statement while the trees are filled after the collect phase (Hibernate's statistics; the counts and times are printed); the framework's renderer classes are called by name, so the test skips itself on a framework release without them |
| `RendererEachTest` | renderer trees built by hand list a contact's related records with an `Each` (a piece that draws every record of a list with another renderer): the tags of each contact through the reverse path `Contact2Tag.contact` as chips (the dump's `contactTagChip`, a chip with `tag.name`), with "no tags" when there are none, and the addresses through `Address.contact` as lines one below the other; for all 40 contacts the chips equal the contact's tags in the database, "Leitner, Lukas" reads "no tags", and a text with the rule "has no address" (the path `Address.contact`, negated) shows for that contact only; the checker finds nothing in these trees; the children of each reverse path are loaded in one SQL statement for all 40 contacts before filling, and filling runs none (Hibernate's statistics; the counts and times are printed); the framework's renderer classes are called by name, so the test skips itself on a framework release without them |
| `RendererGroupsTest` | the dump's playground renderers `contactCard` and `eventWithOrganiserGroup` (trees with titled groups, alerts, separators, icons, text roles and a label–value layout; the Java code of the icon is the dump's expression `contactKindIcon`): a contact card (an icon chosen by Java code, a building for an organisation and a person otherwise; the name as a title and "(since …)" as a small caption on one line; a line; a card titled "Organisation" for organisations only, by the dump's rule `isOrganisation`, whose rows Founded, Website, Email and Part of stand in a label column, "–" for a value the contact does not have; a line; the tags or "no tags"; a warning "No address yet" for a contact without an address) for Austrian Chess Federation, Chess Club Graz and Leitner, Lukas, and an event with an open card "Organiser" below its name and a warning "No date yet" for events 2 and 7; each in the render contexts page, cell and plain, compared with the Filled JSON and plain strings in `src/test/resources/renderer/r2a-goldens.json` (rewritten with `-Dgoldens.update=true`); the plain strings are the same in all three contexts and leave out empty rows, a line next to a hidden group disappears, the card is melted into one line in a cell, where empty rows are dropped; the checker finds nothing in these trees; the framework's classes are called by name, so the test skips itself on a framework release without them |
| `RenderQueryTest` | the render query over GraphQL (`render`, `renderList`), as the web app's renderer playground asks it: `render` gives for `contactCard` (contacts 1, 3, 20) and `eventWithOrganiserGroup` (events 2, 7) in page, cell and plain exactly the goldens of `RendererGroupsTest` (so the backend's render service, with the live configuration and the Java code of the icon, draws the stored trees as the test's own does); with `trace` every part of the tree names the pieces that gave it (the header, the name and the caption pieces of "(since 1898)", the icon named by the Java piece, the row "Part of" by `partOf`, an empty row by its piece) and the plain string stays the same; `renderList` pages the records of a renderer's entity type by id (the tag chips of `contactTagChip`: the tag names of CONTACT_2_TAG, which no provider lists), by default 20 in context plain; an unknown renderer is refused (`BAD_REQUEST`), an unknown record id gives `null` |
| `ListCellsDrawTreesTest` | the places draw the renderer trees, over GraphQL as the web app asks: a list row keeps the plain text under its column key and sends the tree of a cell that is more than text under `@filled` (the contact list's kind as the Badge of `contactKindBadge`, active as the StatusDot of `contactActiveDot`, both drawing the row itself), a text-only cell (`countryCaption`) and a text-only list (`organisations`) send none; a column drawing the row itself sorts by its raw value; the registrations list's event begins with an Icon and ends with the price kind's Badge; `employmentPeriod` reads "2019-09–today" for an open end and "2018-10–2021-06" |
| `RendererInjectableTest` | a renderer tree built by hand on contacts holds a Java piece (`Injectable`: Java code of a new kind of expression, compiled like every expression, that returns pieces; here a badge "organisation" or "person" by the contact's kind and a status dot "inactive" for an inactive contact) and a text whose visibility rule is the dump's form rule `isOrganisation`; for all 40 contacts the text reads as the database says; the Java code also renames its record, which changes only its private copy: no contact's name changes and the session stays clean; the checker finds nothing in the tree; a small load test renders the 40 contacts 25 times and prints the time; the framework's classes are called by name, so the test skips itself on a framework release without them |
| `RendererRowsTest` | renderer pieces written as rows below `addressCaption` load in the order of their `position` among the renderer's own pieces (a row without one last) and the one without a position is the issue `MISSING_POSITION`; a form element's visibility rule that names a path is taken (no issue), one whose path the form's entity does not have is `VISIBILITY_PATH_UNKNOWN`; the rows are removed again (skipped on a framework release without the renderer classes) |
| `RendererGoldensTest` | the records of `src/test/resources/renderer-goldens.txt` (25, a few per renderer: an address without a country and one with all values empty kept in memory, a series and an event without their references, `tLabel` with `newsletter` true, false and empty, the list widgets) render by the renderer's tree to the text written there (plain, de-AT; the texts are those the templates gave before they were removed; the file's header says how to regenerate it) |
| `WriteByDescriptorTest` | the config editor's writes on renderer rows of the playground renderer `contactTagChip` (rolled back): pieces fit below a renderer and an optional group but not below a form or a leaf, new pieces come last in their list, a copy comes right after the original with new codes for the pieces inside and keeps the positions below it, rows a script wrote without a position keep their place, `false` for a rule's `negate` (its default) is stored as no row, the search fields of a renderer are replaced as a whole and in order, other lists are still refused as one value (skipped on a framework release without the renderer classes) |
| `FormActionsTest` | a form's buttons from its flags: every demo form's tree carries the actions slot with only its Save; the test form `tActions` (Delete on) has Save and Delete, in that order, and its stored Action (in a Box, which the form view draws itself) travels with type, label and style; the flags written with `setAppConfigChildValues` as the editor's form panel does (Save off leaves no action); the checker finds nothing in the test form |
| `FormRefTest` | FormRef, one form inside another, through GraphQL: `contactForm.phones` is a FormRef (a derived GRID element with row form `phoneNumberForm`, link `contact`, no columns; the tree says `max` 3) without findings; new, changed and removed children of the test form `tFormRefs` are written with the contact in one save, a refused save writes nothing (not the contact either); `contactForm` takes a third phone of contact 1 and refuses a fourth; max 2 and min 1 (stored children counted) are checked before the save; a hidden FormRef keeps its children; a stored child of another contact is refused; a form must not embed itself through a chain (the insert and the property save are refused, the move by the structure rule); the warnings `FORM_REF_LIMITS` and `FORM_REF_ONE_NOT_UNIQUE` |
| `WizardTest` | a Wizard of Steps, through GraphQL: `newEventWizard` is one Wizard of three Steps with copies of eventForm's Inputs, after Finish eventForm, the add form of the list `events` (rows still open in eventForm), without findings; Finish saves the values of every step in one save, a refused one (a date not in the year) writes nothing; `tContactWizard` saves the contact and its phones in one transaction and refuses without a phone or with a phone that has a message; an Input inserted or moved beside the Wizard and a Wizard put into `eventForm` are refused (`WIZARD_NOT_ALONE`), so are a Step outside a Wizard and an Input in a Wizard; a new Step in the Wizard passes |
| `TableSlotsTest` | a table's slots and an Each shown as a table: the tree of every table carries its actions slots from its flags (`contactForm`'s `addresses`: Add; Edit and Delete; `members` without Add; the read-only `registrations` empty), the test form `tTableSlots` adds its stored extra Add and "Open" after the framework's (its Delete is off); the evaluation answers its title, empty and footer slots; a delete of its rows is refused; the render query draws the test renderer `tAddressTable` as a table (a header per column, a row per address with a cell per column, at most one row and "+1 more", the empty slot for contact 20) |
| `TreeEditorServerTest` | the tree editor's server side over GraphQL, each test in its own editor session restored afterwards: an insert with the kind's required values passes (a Text, a Field, an Icon, an Action) and one without them is refused, an Action in a renderer is refused; an Action goes into a table's actions slot and an Input there is refused; `contactForm`'s Tabs takes a Tab with its label whose content takes an Input, an Input in a Tabs and a Tab outside one are refused; a Group holding an Input moved into an Alert's content is refused ("would no longer be drawn here") and into a Tab's content allowed; `entityRenderers.tree`; `insertConfigNode` at a position and into an empty slot; `moveConfigNode` renumbers the siblings, goes into a Group's content slot and out of a slot; an Input moves inside `addressForm`'s content slot but not out of it; a new Input starts editable; the structure rules refuse and write nothing; a renderer added at runtime has no tree and takes its first piece by an insert into the renderer itself, and a renderer with a tree keeps its entity type; rename and copy carry the derived codes; a step on an older version is refused; undo, redo, "changed since" and restore; the end of a session drops its undo log |
| `FormDesignerServerTest` | the server part of the graphical form designer over GraphQL, each changing test in its own editor session restored afterwards: `bindingProposals` for a form (bound fields, labels, the editor guess `YEAR_PICKER` / `RADIO_GROUP` / `INPUT_EMAIL`, the reverse links with entity, forms and suggested columns) and its refusal of a form of another entity; `configUses` (the uses of `addressForm`, `isOrganisation`, `countryCaption`, and the 14 reload entries naming `kind` in `contactForm`); `records` labelled by `contactName` or `#id` for `PHONE_NUMBER`; a Table with its columns inserted in one step and taken back by one undo; a refused child refuses the whole insert; a new Input's label from its field name; a renamed form renames its content slot; a column added to a stored Table and moved in its list, one step each, and refused in another Table; a new form with its entity and content slot in one step; display pieces count as bound, `edited` only for an Input, the row form by the rule (`suggestedByRule`); the undo steps name their form; a copy without a code takes the smallest free number; `configChoices` |
| `StepHurtTest` | the visibility question of the form designer (`recordsAStepWouldHurt`): moving a test Input on `email` into a Group with the rule `isOrganisation` would empty the email of 25 persons (example "Berger, Anna"); a target without a rule and a field that has the rule already ask nothing; a container's new rule and an add ask the same; a second piece on `email` that stays shown loses nothing |
| `TwoWritersSaveTest` | one field, one writer: two Inputs on `email` in `contactOverviewForm` (one in a Group for organisations): for an organisation the first shown writes and the evaluation names it in `writtenBy`; for a person the hidden one neither writes nor empties; a value only the other sent changes nothing; the warning `TWO_WRITERS` |
| `KindChangeTest` | a Table to inline forms and back (`configKindChange`, `changeConfigNodeKind`): `phones` becomes a table ("at most 3" removed, no columns, editable) and comes back by undo; `addresses` names its 6 columns, the list `allAddresses` and addressForm's table `employees`; `members`, `citizens` and `registrations` are refused with their reasons |
| `DesignerD3ServerTest` | the form designer's steps on several pieces and containers over GraphQL, each in its own editor session restored afterwards: `start` and `end` of `eventForm` deleted in one step and brought back into their cells by one undo; Mandatory on three pieces in one step, refused for a Table; `newsletter`, `active`, `note` moved one down as a block keep their order, two pieces from one parent keep theirs on another page; `venue` and `capacity` wrapped in a Box, the organisation fields in a Group titled "Organisation", a Tabs with a label-less Tab (a warning), a Grid with its columns; wrap refused for pieces not side by side, Tabs, the Wizard and a taken code; unwrap of `name_row`, `contactForm_tabs` (23 pieces in tab order), `eventSteps` (11 pieces in step order), a Group with the rule kept and its reload entries back ("Huber, Lena" still saves), a single Tab and two rules on one piece refused; a rule and hints inserted on `contactForm_tabs` and `eventSteps` (FD86 A), while a second rule, an Input and a Group directly in the Tabs are refused; layouts and hints of `name_row`, `born_row`, `when_grid`, `members`, `year`; the rule tidy-up under the organisation Group (7 out, 1 in, 3 kept, undo, the Group's reload cleaned with `kind`) and `name_row`; `email` moved to Tags & events and the visibility question for a page with a rule |
| `DesignerD4ServerTest` | the form designer's helpers per kind over GraphQL, each in its own editor session restored afterwards: the choices of contactForm's inline forms (each form with its links and what it leaves out, contactForm itself greyed "would show itself"), newEventWizard greyed as the row form of eventSeriesForm's `events` and left out of its own after Finish, the four Address lists of `workplace` with their hints ("no filter", "Java filter", "reads eventForm, newEventWizard", "filter germanSpeakingCountry"), `partOf`'s list "used by partOf in contactForm"; reverse links without wizard forms; paste: `email` into contactOverviewForm, tagForm's `name` and `description` after contactForm's `email` (matched by name, no field) with one undo, `callingCode` into addressForm keeping its reload on `country`, `price` into eventSeriesForm losing its reload on `priceKind`, nothing beside the Wizard, `capacity2` marked as a twin, a deleted source, the table `addresses` whose link points at Contact; employmentForm duplicated for `staff` only (and undone), for eventSteps' after Finish and for a menu entry, refusals; `workplace` dropped back without a list, `createListFor` (`allAddresses2` with `addressCaption`, then "the list exists", undo) and a new `tagCaption` after `tagName` is removed; `phones` at most 1 → 4 contacts (Austrian Chess Federation, 2 phones), at least 1 → 14, at most 2 → none; the wizard proposals of eventForm (one step, `registrations` left out) and contactForm (2 of 4 steps), a wizard made from contactForm with one undo, a table refused; `whenAndWhere` moved first warns `STEP_ORDER` on `date` and `venue` |
| `SessionDataNotDumpedTest` | the dump holds the editor's session tables (`V0074`) but none of their rows |

The framework's Spring tests that photracs ran on the camera model moved
to the demo in five batches, each rewritten on
the demo's forms: config and editor; form values and rules; grids and
parent references; selects and pickers; lists, delete guard and dotted
paths. What they also checked of the photo app's own data stays in
photracs (framework docs, Developer Guide, "Testing").

| Test | On the demo |
|---|---|
| `CompileCheckServiceTest` | the expression editor's compile check: line numbers counted from the user's code, the warning when a class names another entity than the form's (`Address.class` on a `CONTACT` form); the source builder imports `demo.model` and resolves `PhoneNumber` and the enum `ContactKind` through the model's class loader |
| `ConfigEditorBackendTest` | the config editor's mutations on views and forms built at runtime (`b3…`): values set, changed and cleared in place, older duplicate rows removed, wrong parent types and view codes used twice (`contacts`) refused, dangling references and unknown attributes reported (`nationality.noSuchAttribute` on a `CONTACT` form) |
| `ConfigSafetyNetTest` | a broken row never stops the configuration, a change that would add a problem is rolled back, a valid one swaps in with a new version; deleting an element removes the `ReloadOnChangeOf` rows naming it (elements `employer` and `fromMonth`, as in `employmentForm`); `employmentForm`'s elements are built in the order of creation |
| `EntityTypeNameCheckTest` | an unknown entity type name is reported at load and refused at write and over GraphQL (on `contactForm` and the first provider and renderer) |
| `GuideFindingsTest` | on `tFields`: a rule must name a boolean expression, an editability rule sees the stored record or a new record's values (`jobTitle` starting with "ok"), a broken binding is never written, a refused mutation is a bad request; a renderer without sort fields sorts by its tree's paths (`contact.nationality.name`); a `ContextBinding` without values on the grid `contactForm.addresses` is hinted |
| `FormValuesEndToEndTest` | on `tFields`: the dotted `employer.foundedYear` is loaded through the relation, follows a changed employer and is never written; on `addressForm` a blank mandatory `city` is refused; on `employmentForm` an enum (`type`) and a `YearMonth` (`fromMonth`) are saved |
| `EditabilityTest` | on `tFields`: the stored `Editable` rows (the dotted `tEmployerFounded` locked, `tEmployerWebsite` editable on purpose), a new element starts as not editable, the editable dotted website writes through to the employer, an editability rule drops the value, a form without an editable field is hinted |
| `ValidityRuleTest` | `addressForm`'s year rules (own message on `from`, the standard text of the cross-field rule on `to`, the founding year of the contact read from the parent), pending rows of `contactForm.addresses`, `eventForm`'s hidden `price` / `maxPrice` saved empty, `tValidity` (a rule on a dropdown, rules that crash or give no answer, a visibility rule that cannot decide), the locked `tCapacity` of `tLockedPrice`, wrong numbers as field messages, the GraphQL check, integrity warnings |
| `VisibilityEvaluationEndToEndTest` | `employmentForm.workplace` is hidden without an employer and shows with the employer's addresses as options once one is chosen |
| `YearPickerTypeTest` | `addressForm.from` is a `YEAR_PICKER` (read, sent over GraphQL), has no range of its own (only `addressFromYearValid` speaks) and saves a whole number |
| `EnumOptionsTest` | the SELECT `addressForm.type` and the RADIO_GROUP `phoneNumberForm.type` get their enum's constants, other elements none, also over GraphQL |
| `FormTreeTransportTest` | every form's `dataForms.tree` (version 1, the content slot with its fields) matches its flat `elements`: order, ids, type and binding, flags, row form, columns, the enum options of `phoneNumberForm.type`; the forms query of the released test kit 0.7.0 still runs, a table comes out with the type `GRID` (`contactForm.addresses`); with `-Dform.tree.fixture=<file>` it writes the forms as the library's configuration fragment asks for them, the fixture `test/fixtures/demo_forms.json` of the library, and with `-Dform.evaluation.fixture=<file>` the evaluation answers of `contactOverviewForm` for the contacts 3 and 11 with their filled pieces, the library's `test/fixtures/demo_overview_evaluation.json`, and with `-Dconfig.kinds.fixture=<file>` the kind descriptions (holds, action types, `refersTo`), the library's `test/fixtures/config_kinds.json` |
| `GridSurfaceResolverTest` | `contactForm.addresses` resolves to `Address` through its provider `allAddresses`, the provider-less `contactForm.phones` to its row form's `PhoneNumber`; wrong form or element codes are refused with their name; the config check variant gives null instead of failing |
| `GridDataEndToEndTest` | `contactForm.staff` of 9 Donau Software shows its five employments in the provider's order (`fromMonth` descending) with the dotted column `employee.nationality`; an unsaved organisation has no rows |
| `GridRowFormTest` | `contactForm.members` names `contactForm` with `GridAllowAdd` false, `staff` names `employmentForm`; the provider-less `tPhones.phones` (the test form with contactForm's phone table as it was before its phones became a FormRef) and `eventSeriesForm.events` show their rows sorted by id; a provider of another type than the row form and a table with neither give their warnings (on `tPhones.phones`) |
| `ParentReferenceTest` | the edited record's children only: plain (`tPhones.phones`), two references on one form (`jobs` by employee, `staff` by employer), self (`members` by `partOf`), dotted (`eventSeriesForm.registrations` by `event.series`), nullable (`addressForm.employees` by `workplace`); an unsaved record has no rows; the server sets a new row's parent (a forged contact is ignored) and the new parent of pending rows; the config warnings and hints of a wrong, unknown or dotted reference and of a binding on it (no "+" warning for a read-only table with a row form); a pending row of a table without reference is refused before anything is saved |
| `PendingChildrenSaveTest` | a new event series is saved with two pending events, and with a pending event that has a pending registration (three levels); a pending event whose venue is not an address of the new series' organiser is refused before anything is saved |
| `ReadOnlyGridTest` | the five read-only tables (`contactForm.registrations`, `eventSeriesForm.registrations`, `addressForm.employees`, `countryForm.addresses`, `countryForm.citizens`) refuse a delete and a row added pending or with a parent link |
| `FilteredEntitySelectEndToEndTest` | `employmentForm`: `employee` and `employer` offer the 30 persons and the 10 organisations (providers with a fixed filter); `workplace` offers only the chosen employer's addresses (the filter class of `addressesOfEmployer`) and none without employer; an employment saves with such an address or without one, and is refused with another employer's address or without its mandatory job title or employer; on `tFilterValues` a filter value from a `SCALAR_VALUE` snippet sees the form although its provider has no filter class (event 8: Donau Software's 2 addresses), on `tListValue` a `LIST_VALUE` for `IN` gives its tags VIP and Press, an empty or null list gives no rows, and a `LIST_VALUE` on another operator or a single value on `IN` is a config warning (the single value then acts as a list of one) |
| `LockedSelectEvaluationTest` | `employmentForm` as opened from `contactForm.staff`, the employer locked: shown as text with no option list (stored, missing, empty), the open `employee` select still gets its options and the locked employer still filters `workplace`; without the lock the employer gets its options |
| `SearchableSelectTest` | on `tSearch`: `tAnyCountry` over the 249 countries is searched by typing (any case, trimmed, `%` and `_` literal, at most 50 a page, also over GraphQL), `tAnyTag` keeps its plain list of 6; `tCountryBare`, whose renderer has no search fields, is hinted until it gets one; the unsaved employer filters `employmentForm.workplace` |
| `ProviderListQueryTest` | the generic list query `providerList`: a search over the 249 countries counts all 4 matches and pages them, the page size is capped at 50 (default 25); a provider keeps its fixed filter (`euCountries`), its expression parts are left out and flagged (`addressesOfEmployer`, `venuesOfOrganiser`: all 45 addresses, `formFiltered`); a renderer of another entity type is refused with a `BAD_REQUEST`; the built-in lists `cy:elementTypes` and `cy:enumValues:SortDirection`; a provider named `cy:people` is warned about (`RESERVED_PREFIX`) and never listed |
| `PickerCandidatesEndToEndTest` | the column pickers of `contactForm.staff` (9 Donau Software): `employee` and `workplace` offer only the values of the table's rows, narrowed by the other columns' filters but not by their own, found by name or by the e-mail the label does not show; `employee.nationality` (`RestrictByVisibleRows` false) offers all 249 countries; `contactForm.registrations`' `event.series.organiser` walks two relations; for an unsaved organisation the pickers are empty unless pending rows name values (also through the dotted column); a string column or an unknown key is refused |
| `ListFilterAndSortTest` | `%` and `_` in a text filter are plain text (only person 40 "a_b, Alex" has a `_`); the filter examples use every filter operator, `AND_GROUP` and `OR_GROUP` (`newsletter` 16, `attention` 9, `atEmails`, `oldOrganisations`, `germanSpeaking` with `IN`, `former`, `partTime`, `withFee`, `large`, `euCountries`), user filters `>=` and `<=` on `workloadPercent`; `employments.employer` and `registrations.event` (a renderer without sort fields, over two relations) sort by the text they show; the shown-text sort fields of a renderer with two sort keys (`eventCaption`), without any (`addressCaption`: the paths of its tree, the optional groups' rules add none) and over two relations (`eventWithOrganiser`, ending with its Badge's `priceKind`) |
| `ListViewExpressionFilterTest` | the test list `tExpressionProviderList` on `addressesOfEmployer` (only an expression filter) shows all 45 addresses; expression conditions are left out of a list view's filter, an emptied group disappears |
| `EnumValuesServiceTest` | the ENUM column `type` of `employments`: all four employment types without a filter, only those of the filtered employer's rows (Donau: EMPLOYEE; Nordlicht: EMPLOYEE, FREELANCER; the chess federation: all four), pending values added in declaration order, an unknown pending value dropped |
| `DeleteGuardTest` | deleting the Alpine Hiking Association (4) from `contacts` is refused naming six referrer kinds, its member among them (the same type); Austria (14) from `countries` names three kinds with the "…" form; the workplace address 17 is refused in the grid `contactForm.addresses`; a new organisation with a pending phone is refused until the phone is deleted in `contactForm.phones`, then deleted |
| `ViewNodeAllowAddTest` | the filtered lists (`persons`, `organisations`, the filter examples, `euCountries`) hide "+" by a `ViewNodeAllowAdd` row, the main lists have no row and keep it |
| `PendingDotPathResolverServiceTest` | pending rows of `contactForm.staff` (`EMPLOYMENT`): the direct column `employee`, the related column `employee.nationality` ("Austria (AT)"), two rows in one call, no id, a row without the first segment, no renderer, the table scope; `REGISTRATION`'s `event.series.organiser` over two relations |

All of them build their rows at runtime and delete them afterwards; the
tests that save records go through `DataFormSaveService` and delete new
records or put changed ones back.

## Browser tests

The demo has its own browser tests, like photracs' `photracs_tests_ui`,
but in a folder of the backend repo: `cyrodracs_demo/ui-tests/`. It is a
Maven project of its own (not a module of the demo's `pom.xml`, so
`./mvnw test` in the demo never starts a browser) on the framework's UI
testkit `cyrodracs-testkit`, the same release as the backend and the web
app (`v0.10.0`); locally its own private switch
`ui-tests/.mvn/maven.config`, which `tools/ensure-framework.sh` writes
together with the demo's, points it at the testkit installed from
`../cyrodracs`.

```bash
cyrodracs_demo/ui-tests/run.sh                    # all tests, prints a summary
cyrodracs_demo/ui-tests/run.sh -- WalkThroughTest # only one class
cyrodracs_demo/ui-tests/run.sh --help             # options (--rebuild, --keep-running, --headed, …)
cyrodracs_demo/ui-tests/run.sh --build-only       # build what changed, then exit
cyrodracs_demo/ui-tests/run.sh --no-build         # test without building
cyrodracs_demo/ui-tests/run.sh --guide-shots -- GuideScreenshotsTest   # the guides' screenshots
```

`--build-only` and `--no-build` split building and testing; with
`--ports <backend> <web>` (an own web build `.cache/web-<port>`),
`--reports-dir` and `--run-id` two runs can test at the same time without
sharing anything but the builds. The artifacts of the last 3 runs are
kept (`UI_ARTIFACTS_KEEP=<n>`). Details: the framework's Developer Guide,
"Running them" (photracs' runner, of which this one is a copy).

`run.sh` builds the demo jar and the web app (on the library's working
copy, with the test IDs switched on) only when their code (for the jar
also the installed framework jar) changed, builds
a fresh database from the dump with `db/demo-db.sh build`, applies the
test-only configuration `src/test/resources/test-config.sql`, starts the
backend on **8191** and the web app on **8292** (the dev app keeps 8091 /
8384, photracs' UI tests 8181 / 8282), runs the tests headless and stops
everything. Logs and the screenshot and trace of a failed test are in
`ui-tests/artifacts/<run>/`.

The tests: `AppLoadsTest` (every menu node at every depth, the list
`tLevel5` on level 6 too, the app's name in the
title, the seed in the contact list, the text of a static page),
`RendererPlaygroundTest` (the menu entry **Renderer playground** below
the configured views opens the playground with `contactCard` and the
first contact in context page: the plain text of Austrian Chess
Federation and the drawn card with **Organisation**, **Founded** and
the chip **Partner**; contact 20 shows **No address yet**; context
cell draws one line of a cell's height with the same plain text;
`eventWithOrganiserGroup` for event 7 draws the card **Organiser** and
**No date yet**; each plain text equals the render query's answer),
`GuideScreenshotsTest` (only with `run.sh --guide-shots`, else skipped:
the screenshots of the guides, written into the docs repos'
`docs/screenshots/`: `contactForm` of Anna Berger with the picture and
with the tab **Addresses** (the phone cards), the wizard of a new event on
its first step, after a Next refused by the end time and on the last step
with the summary, the tree editor and the renderer playground; nothing is
saved),
`TreeEditorTest` (the configuration editor's tree editor: a piece of
`eventWithOrganiserGroup` moves down with Alt+↓, saved at once, and Undo
puts it back), `FormDesignerTest` (the graphical
form designer: in the designer of `contactOverviewForm` a click on the
field `email` and on the place below `website` stores an Input `email`
with `INPUT_EMAIL`, label "Email", editable; the Preview draws the form
for "Donau Software GmbH"; Undo takes the Input back), `FormDesignerD2Test`
(the designer's screen, 14 tests on `contactOverviewForm`, `contactForm`
and `eventForm`, each restoring the seed afterwards: fields dragged into a
group, between groups and onto another tab's header; the visibility question on a move, an add and a container's
rule with "Berger, Anna" as example; a list dropped as an editable Table
without columns and its "chosen for you" row form; a linked value
`nationality.callingCode` as a display; the red place with its reason; the
form's flags as ghost buttons; one Undo across forms; a column from a
linked record with its renderer; the right-click menu with Duplicate,
Rename and Change to; deleting a container with the pieces inside),
`FormDesignerD3Test` (the designer's pages, layout and wrap, 20 tests on
`contactForm`, `contactOverviewForm`, `eventForm` and `newEventWizard`,
each restoring the seed afterwards: tabs and steps one page at a time;
Move to tab / step by the menu and by holding a piece over a header; a
tab's label saved in its panel; the Preview at phone width with the tabs
as a dropdown and the wizard's "Step 1 of 3"; Ctrl+click and Shift+click
selections wrapped in a Box, deleted with one undo and moved to a tab as
one block; wrap greyed for pieces not side by side; a Group's title; the
organisation fields wrapped in a Group with the rule `isOrganisation` and
its tidy-up, unwrapped with the rule kept; Unwrap of the Tabs; the span
handle of `year` and `when_grid` side by side; the height share of
`members`; a new tab without label and the tabs reordered),
`FormDesignerD4Test` (the designer's helpers per kind, 19 tests, each
restoring the seed afterwards: copy and paste from `tagForm` into
`contactForm` with the "please check" list, a Step and a selection into
the open page where nothing else fits, greyed for a Tab beside a Group;
Ctrl+D on `capacity` and on a wizard step with unique codes; Duplicate for
this place on `employmentForm`'s `staff`; a dropped select with ⚠ "no
list" and its lists' hints (`workplace`, `partOf`); the inline forms
`phones` with their box, their limit in the live app, their cards in the
Preview of "Berger, Anna" ("0664 123 4567") and the question
"4 contacts … Austrian Chess Federation"; a form that would show itself
greyed; a double-click on `phones` opening phoneNumberForm with its banner
for its four uses; Ctrl+C right after the switch to the designer; `newEventWizard`'s
banner, panel, a step "Notes" and the step-order ⚠; New wizard from
`eventForm` and `contactForm`),
`FormWidgetsTest` (the form widgets only a browser shows: CHECKBOX and
TOGGLE, SLIDER, RATING, DATE_PICKER, TIME_PICKER and DATE_TIME_PICKER,
also locked; each changed on a record of the seed, saved, and checked in
what the backend stored; eventForm shows its title "Event"; a time before the start is refused; a new form
starts with the entity's defaults, Active ticked and the slider at 100;
a tap on the current star clears the rating and saves it empty) and
`WalkThroughTest`, the
configuration-driven walk-through of the framework's testkit (framework
docs, Developer Guide, "Testing", "The walk-through")
on the demo's lists, forms and tables. Nothing is left out for the
walker's sake: it creates a new contact (it fills the person's fields
once the kind shows them), finds a new registration through the filter
of its event column, and accepts `contactForm.created`, locked on purpose
(`Editable` false); the suite lists no known gap. `FormWidgetsTest`
drives the widgets through the testkit's `Field` (`isChecked`, `toggle`,
`slideTo`, `rate`, `pickDay`, `pickTime`, `pickDayAndTime`, `clearPicker`
and the like) and saves with `EntityForm.save`. `PendingChildRowTest` adds a phone
(MOBILE) to a new contact as a card of the FormRef `contactForm.phones`
("Add", the child's form `form.contactForm.phones.0`), where it waits
unsaved until the contact is saved with it; then the backend holds the
phone under the new contact; the test deletes both again so the walk-through
sees the seed unchanged. `WizardFlowTest` adds an event through the
wizard of the list Events: Next on step 2 with an end before the start is
refused by the server rule and marks the step, a visited step opens from
the step bar, another year chosen there empties the date and step 2
shows it empty (the times stay), the last step shows the summary, Finish saves and opens the
new event in eventForm (deleted again); it uses the wizard's raw test ids,
since the release check compiles it on the released testkit. Since the library builds the menu from
the flat list of view nodes (gap 19 closed), the walk-through also walks
`tLevel5`. `ConfigEditorCodedFormTest` opens the config editor on a
list's sort field, drawn from the library's coded form
`cyConfig_sortField`, drives it through the testkit's `Field` (the field
from a completion, the direction from `cy:enumValues:SortDirection`),
saves once the form's checking marker says the checks are done, and
sets the value back. The walk-through also opens the list
**Contact overview**, whose form shows five display pieces and one
input field.
