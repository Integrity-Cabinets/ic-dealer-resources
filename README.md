# IC Dealer Resources

Data and code for the Dealer Resources section of the Integrity Cabinets website.

- `resources.json`: everything the page shows (sections, resources, header). The widget reads it straight from this repo, so a saved change shows up within about a minute.
- `widget/ic-resources-widget.html`: paste the whole file into the Squarespace Code Block. Only needed again when the widget's look or behaviour changes, not for content edits.
- 2020 Design catalog ZIPs are published as GitHub Releases (tag = catalog version code).

## Section fields (`tabs`)

| Field | Example | Notes |
|---|---|---|
| `id` | `install` | Don't change once in use; resources point at it. |
| `label` | `Installation` | Section name. |
| `description` | `Install sheets, hardware…` | One sentence on the section card. Optional. |
| `icon` | `wrench` | One of: book, calculator, layers, hood, presentation, clipboard, wrench, shield, ruler, folder, video, tag. Optional; guessed from the name if left out. |

## Resource fields (`resources`)

`tab`, `title`, `meta`, `badge`, `url`, `featured`, `new` as before, plus:

| Field | Values | Notes |
|---|---|---|
| `type` | `pdf`, `zip`, `web`, `video`, `file` | Sets the "Download / Open / Watch" label and the file-type counts. Optional: guessed from the link (`.pdf`, `.zip`, GitHub release, YouTube…). Google Drive links can't be guessed, so set it for those. |

A `new` date shows the New pill for 60 days.
