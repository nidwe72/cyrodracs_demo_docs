---
covers:
  cyrodracs_demo:
    - src/main/java/demo/model
verified:
  cyrodracs_demo: d193862
---

# The model

The demo's ten entity classes live in the package `demo.model` of
`cyrodracs_demo` (setting `cyrodracs.app.model-package=demo.model`), with
five enums. Its source of truth is the code; the class diagram below
(`docs/diagrams/demo-model.puml`) is written by hand from it and is updated
with the model.

```{uml} diagrams/demo-model.puml
:caption: The demo's entity classes and enums (package `demo.model`)
:alt: Class diagram of the demo entities: Contact with Address, PhoneNumber, Country, Tag through Contact2Tag, Employment, and EventSeries, Event, Registration
```

## Contacts

- **`Contact`** is a person or an organisation (`kind`, enum
  `ContactKind`). A person has a first and a last name, a birth date and a
  nationality (a `Country`); an organisation has an organisation name, a
  founding and a closing year and a website. Both have an e-mail, the flags
  `newsletter` and `active`, a note, a `picture` (the address of a photo
  or logo, a relative path of the demo backend such as
  `/pictures/contact-11.png`; see {doc}`data`) and the creation time
  `createdAt`. The
  shown `name` is filled from the kind's fields ("Berger, Anna"). An
  organisation can be part of another (`partOf`, a contact of the same
  class); a rule refuses circles.
- **`Address`** and **`PhoneNumber`** belong to one contact and name a
  country; an address has a type (`AddressType`), a validity in years
  (`fromYear`, `toYear`), a primary flag and coordinates.
- **`Tag`** and the link entity **`Contact2Tag`** (table `CONTACT_2_TAG`,
  with a note) give contacts any number of tags; one tag at most once per
  contact.
- **`Employment`** links a person (`employee`) to an organisation
  (`employer`), optionally at one of the employer's addresses
  (`workplace`), with a job title, a type (`EmploymentType`), the months
  `fromMonth` and `toMonth` (`YearMonth`) and the workload in percent.
- **`Country`** holds the 249 ISO countries: code, name, calling code and
  whether it is an EU member.

## Events

- **`EventSeries`** is a recurring event of an organisation (`organiser`),
  unique by organiser and name.
- **`Event`** is one year of a series (unique by series and year) with a
  date, start and end time, a venue (an address of the organiser), a
  capacity and a price: `priceKind` (`PriceKind`) is free, a fixed `price`
  or a range from `price` to `maxPrice`.
- **`Registration`** is a person (`attendee`) registered for an event
  (unique by event and attendee), with the registration time, a paid flag,
  a rating and a comment.

So the menu group **Events** goes three tables deep: series, their events,
the events' registrations.

## How values are stored

Dates and clock times are stored as ISO text: a date `1990-04-01`, a time
`18:30` (seconds only when not zero), a date-time `2026-06-01T18:30:00`,
always with `T`, and the employment months as `YYYY-MM`. The four unique
rules over several columns (`uk_contact_2_tag_contact_tag`,
`uk_event_series_year`, `uk_event_series_organiser_name`,
`uk_registration_event_attendee`) have a name; three are
`@UniqueConstraint`s, the registration's is a unique `@Index`. The two
columns of the event series' rule have no explicit names (their default
names `organiser_id` and `name` are the physical ones), the others carry
explicit names; the framework's save check finds them either way. The dump
holds their unique indexes (see {doc}`data`). The prices
(`Event.price`, `maxPrice`) are `BigDecimal` in a `numeric(38,2)` column:
SQLite stores 12.50 as the number 12.5, and the framework gives it its
scale back when it loads the record.
