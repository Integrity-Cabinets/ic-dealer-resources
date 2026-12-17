# IC Dealer Resources

Data and code for the Dealer Resources section of the Integrity Cabinets website.

- `resources.json`: everything the page shows (sections, resources, header). The widget reads it straight from this repo, so a saved change shows up within about a minute.
- `widget/ic-resources-widget.html`: paste the whole file into the Squarespace Code Block. Only needed again when the widget's look or behaviour changes, not for content edits.
- `admin/index.html`: the Resources Admin, at https://integrity-cabinets.github.io/ic-dealer-resources/admin/ once GitHub Pages is on. It always opens what's live, so it works the same on any computer. The only per-computer step is pasting a GitHub token in Settings.
- `admin/share.html`: **Share links**, reached from the admin's top bar. Tick resources, add a note, then copy one link (or open an email with it) that opens a branded page listing only those items, at `share/`. You can also copy single direct links. It needs no token and changes nothing. The picked items travel inside the link, so there's nothing to clean up. The page only shows files from this repo or items in `resources.json`. Anyone with a link can download, and links don't expire; to stop a file being downloaded, remove or rename it.
- `files/`: downloads uploaded through the admin's **Upload file** button. They're served at `https://integrity-cabinets.github.io/ic-dealer-resources/files/<name>`. Keep each file under 50 MB; bigger files go on a Release.
- The band at the bottom of the page (this week's fuel surcharge, lead times and announcements) reads its data from the [ic-fuel-surcharge](https://github.com/Integrity-Cabinets/ic-fuel-surcharge) repo. The surcharge updates itself every week there. Lead times and announcements can be edited in the admin under **Bottom of the page**. To hide the band, set `FUEL_ON` to `false` in the widget.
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

## One-time setup: turn on GitHub Pages

Repo → **Settings** → **Pages** → Source: **Deploy from a branch** → Branch: **main**, folder **/ (root)** → Save. After a minute or two the admin and uploaded files are live at the addresses above.

## Token for the admin

github.com → your picture → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → Generate new token.
Resource owner: **Integrity-Cabinets**. Repository access: **ic-dealer-resources** and **ic-fuel-surcharge** (the second is only needed for editing lead times and announcements). Permissions: **Contents: Read and write**. Expiration: 1 year.
Paste it in the admin under Settings. It stays in that browser only.
