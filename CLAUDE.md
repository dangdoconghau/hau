# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

**TB Đào tạo** is a training-management web app for the Phòng Đào tạo (training office) of a driving school (Trung tâm GDNN Lái xe Thái Bình). It covers courses and BC1 reports, students, schedules, DAT review, exams, and printable templates. The UI and all user-facing text are in Vietnamese, and the user works in Vietnamese.

There is no build step, package.json, linter or committed test suite. The entire app is one file, `index.html`, about 2,000 very long lines: CSS at the top, then one `<script>` block.

## Files

- `index.html`: the whole app.
- `functions/api/[[path]].js`: the data server on Cloudflare D1. It is shared by both deploy modes.
  - `GET /api/ping`: no password needed.
  - `GET /api/sync?since=<ver>[&after=<k>]`: when `after` is given, the response is paged 120 docs at a time and `more` holds the next cursor.
  - `POST /api/write {ops:[{k,v}]}`: `v=null` deletes the doc.
  - Authentication: the `X-App-Pass` header must equal the `APP_PASS` secret.
  - The D1 table `docs(k, v, d, ver)` stores each value `v` as a raw JSON string. The server builds the sync response by string concatenation and does not run `JSON.parse` on stored values. Keep it that way to stay under Workers CPU limits.
- `worker.js` and `wrangler.jsonc`: the Worker entry point. It routes `/api/*` to the function above and serves everything else as static assets. `.assetsignore` keeps server files and `*.md` from being served.
- `HUONG-DAN-CLOUDFLARE.md`: the user-facing deploy guide, in Vietnamese.

## Storage architecture (read before touching data code)

The global state `S` is persisted by `save()` in one of three modes, chosen in `initDb()`:

1. **`db` mode on claude.ai.** The page is published as a claude.ai artifact, and data goes to the artifact's database via `collection().onSnapshot` and `doc().set/delete`.
2. **`db` mode on Cloudflare.** `detectCloud()` pings `/api/ping`. If it answers, `cloudDb(api, pass)` returns an object with the same interface as the artifact database, backed by `/api/sync` (polling) and `/api/write`. The rest of the app cannot tell the two `db` modes apart.
3. **`local` mode.** Data goes to `localStorage` under the key `LS_KEY='tb_daotao_v1'`. BC1 copies and templates are stored separately under `LS_KEY+'_bc1'` and `LS_KEY+'_forms'`.

In both `db` modes, `toDocs(S)` splits state into documents keyed `collection/id`. The allowed collections are listed in `COLS`.

- **Document layout:**
  - Students are grouped into `roster/<courseId>`.
  - Sessions are grouped by month into `sessions/<yyyy-mm>`.
  - Exam results are split into chunks of 120 as `examres/<examId>-<n>`.
  - DAT rows are split into `datsess/*`.
  - Large binary blobs (`bc1files/*`, `forms/*`) are stored base64-encoded in 200K-character chunks. WeakMap caches avoid re-serializing them.
- **Saving:** `save()` compares the new documents against `DB.synced` and writes only the ones that changed.
- **Loading:** `rebuild()` reassembles `S` from the `remote` maps and re-renders only when the signature changes.

**Adding a new persisted collection** requires all of the following:

- add it to `COLS`;
- add it to `emptyState()`;
- add it to `toDocs()`;
- add it to `rebuild()`;
- add it to `restore()` (backup import);
- handle the local-mode branch of `save()` and its load path;
- add it to `docStr()` if its values are large and immutable.

Display preferences (theme, font size) are stored per user in `localStorage` (`_prefs`) and are not shared.

## App structure

- **Routing** is hash-based, for example `#course-<id>` and `#exam-<id>`.
  - `route()` sets `curPage` and `curId`.
  - `renderPage()` looks up the `P` map, `pgXxx() → HTML string`, and writes the result into `#content`.
  - A new page needs an entry in `TITLES`, the `P` map, and the sidebar list (`NAV_DT`).
- **Rendering** is done with template-literal HTML. Always pass user data through `esc()`. Event handlers are inline `onclick="fn(...)"` attributes calling global functions.
- **Shared helpers** include `openModal`, `toast`, `ic(name)` (icons), `fmt` (dates) and `norm` (strips Vietnamese accents for search).
- The script is organized into banner-commented sections, `/* ===== NAME ===== */`. Grep for them to navigate.

### Matching students across modules

- `findStudent(q)` in the `GHÉP HỌC VIÊN` section is the single matcher used by BC1, DAT (`datMatch`), Cabin (`cabLink`) and Exams (`matchStudent`). Use it for any new import.
  - Order: DAT code → `maDK` (Mã học viên, MA_DK in BC1; the cabin files call it "Mã học viên") → CCCD → name + date of birth → name only, and name only is used only when exactly one student in the given course matches.
  - It never links when `maDK`, CCCD or date of birth conflict. Several matches return `{s:null, amb:[...]}` and nothing is linked automatically. The user decided this to avoid mixing up twins and people with the same name.
  - Manual pickers use `stuOptions(q, currentId)`, which lists the ambiguous candidates first with date of birth, CCCD, course and address.
  - Lookups go through an index (`stuIdx`). It is reset in `save()` and `rebuild()`.
- `renderPage()` keeps the focused `input[data-f]` element in place (`keepFocusRender`) instead of re-creating it. Re-creating it broke Vietnamese composition on phone keyboards. Search boxes must keep a stable `data-f` and DOM position.

### Sections

- `COURSES (BC1)`:
  - Imports BC1 XML from the national system and keeps every field.
  - The original file is stored and can be exported as Excel.
- `STUDENTS / CANDIDATES`.
- `DUYỆT DAT`: DAT driving-session review.
- `SCHEDULE`.
- `EXAMS`: imports exam results.
- `MẪU BIỂU IN` (print templates):
  - Users upload Word or Excel template files containing `{tags}`.
  - Word files are filled with docxtemplater.
  - Excel files are filled with ExcelJS. In Excel, a row containing `{list.field}` is repeated once per item in the list.
  - Template libraries are loaded lazily from jsDelivr through `needLib()`.
  - Available tags are defined in `F_COMMON`, `F_HV`, `F_KHOA` and `F_KY`, with builders `fHv`, `fKhoa` and `fKy`.
  - Error messages are translated to Vietnamese in `DXE`.
- **Administrative units (DVHC)**:
  - `DVHC_P` (34 provinces) and `DVHC_RAW` (3,321 wards) embed the catalogue in force after the 01/07/2025 reorganisation.
  - `dvhc(code)` and `fullAddr(street, code)` use them to expand `NOI_CT_MA_DVHC` / `NOI_TT_MA_DVHC` from BC1 into full addresses.
  - Pre-2025 codes are not mapped.
- `xlsx-js-style` is loaded eagerly from a CDN and handles general Excel export.

## Versioning and release workflow

- **Versioning:** each release adds an entry at the top of the `CHANGELOG` array in `index.html`, in the form `[n, 'YYYY-MM-DD', 'Vietnamese description']`. `APP_VER` is derived from that first entry and shown in the sidebar.
  - A new feature gets the next whole number (`20`, `21`, …).
  - A small update or fix to the current feature (a label, a filter, a tweak) gets a point version written as a string: `'20.1'`, `'20.2'`, … The user asked for this.
- **Commits:** messages follow the pattern `vN: <short Vietnamese summary>` (for example `v20.1: …`).
- **Deploy:** pushing to `main` on GitHub (`dangdoconghau/hau`) makes Cloudflare Workers Builds redeploy automatically.
- **claude.ai artifact:** the same `index.html` is also published as a claude.ai artifact. Republish it with the artifact tools, setting `base_version` to the live version.
- **Git tags:** pushing tags is blocked (403).

## Testing

There are no tests in the repo. Changes are verified with ad-hoc Node and Playwright scripts:

1. Load `index.html` from a local file or a local server. The app then runs in `local` mode.
2. Drive the UI, for example by importing a sample BC1 XML file.
3. Assert on the DOM or on `S`.

Chromium and Playwright are preinstalled in the cloud session, so `require('playwright')` works. To test Cloudflare mode, run the Worker locally with `npx wrangler dev`, which uses a local D1 database. Set `APP_PASS` in `.dev.vars`. The repo has no `.gitignore`, so never commit `.dev.vars`.
