# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

**TB Đào tạo** is a training-management web app for the Phòng Đào tạo (training office) of a driving school (Trung tâm GDNN Lái xe Thái Bình). It covers courses and BC1 reports, students, schedules, DAT review, exams, and printable templates. The UI and all user-facing text are in Vietnamese, and the user works in Vietnamese.

There is no build step, package.json, linter or committed test suite. The entire app is one file, `index.html`, about 2,000 very long lines: CSS at the top, then one `<script>` block.

## Project status (read first)

As of 2026-12-19 the latest version is **35**.

- **Live site:** https://hau.dangconghauu.workers.dev. It runs on the Cloudflare Worker `hau` with D1 database `tb-daotao` and secret `APP_PASS`.
- **Main repo:** `dangdoconghau/hau`. The local checkout is `C:\Users\Window\Desktop\hau`. This repo is the only copy to develop.
- **Abandoned copy:** `Desktop\daotao-laixe`, published at `dangdoconghau.github.io/daotaothaibinh` with Worker `daotaothaibinh-api`. Its D1 database was deleted, so it is broken. Do not develop it, and do not mix its code in except by copying whole sections.

Recent releases (full list in `CHANGELOG` in `index.html`):

| Version | Change |
|---|---|
| v20 | **Duyệt Cabin.** Imports cabin report Excel files from 2 machines. A row is Máy 1 when the time looks like `02:00:48` and Máy 2 when it looks like `02h11p`. A student who passes on either machine has passed. Re-imports dedupe rows and never downgrade a pass. Supports manual edits and a column picker, and exports to the standard report form. Data lives in collection `cabin/<courseId>`. |
| v20.1 | The cabin filters are now Máy 1 / Máy 2. |
| v21 | **5 skins** (`data-skin` 1–5 plus the default), CSS only. Each has dark and light variants and its own animations. They are switched from the palette button in the topbar or in Settings, and saved per viewer. |
| v22 | **Shared student matching** (`findStudent`; see below). Fixed Vietnamese typing on phones in the search boxes (`keepFocusRender`). |
| v24 | **3 skins on the 60-30-10 colour rule** (6 Kem & Navy, 7 Băng & Đại dương, 8 Bạc hà & Tím), plus interaction motion for every skin: View Transition skin fade (`withFade`), button ripple, sliding tab indicator (`segSchedule`/`segRun`, measured in rAF), modal pop, toast slide, card stack and KPI count-up (`kpiCount`), tick pop. |
| v24.2–24.3 | Display settings moved to their own page `#giaodien` (`pgGiaoDien`); `#caidat` keeps norms and data. The tap-feedback styles of v24.1 were removed at the user's request. |
| v25 | **Skin 9 "Kính mờ"** (glassmorphism): user-chosen accent plus 6 gradient backgrounds (`GLASS_BG`, `s.glassBg`). **Collapsible sidebar for every skin** (`toggleMini`, `s.sideMini`, Ctrl+B, `data-side=mini`, tooltip `#sidetip`, desktop only ≥821px) and a hover highlight that glides over menu items (`sideHlInit`). The sidebar frame is built once; only `.side-in` re-renders. |
| v26 | **Exams under the old rule (before 01/07/2026).** Per-exam checkbox `e.oldRule` (`exOld(e)`; legacy exams default to `date<2026-07-01`). Old-rule exams take the result text straight from the file's "Kết quả sát hạch" (`r.kq`), the formula (`kqFormulaOld`, `ndParts(nd,true)` with M) is only a fallback, and they show the Mô phỏng columns (`mpD`, `mpK`) between LT and Hình. A non-persisted flag `r._or` (set by `exFlagAll`) lets `kqText`/`rclass` avoid exam lookups. One-time migration `exMigAll` (deferred via `exMigSoon`, skips exams whose results have not all arrived) fixes steps only where `s.examResult.examId===e.id` and the user has not set the step by hand (`examResult.userStep`, set by `markUserStep`). |
| v27 | **LT online by subject** (spec: `Desktop\onl.md`). Section `LÝ THUYẾT TRỰC TUYẾN (LT ONLINE)`: per-student `s.ltd={MON:{gt,on,kt},at}` on the roster; shared subject table `S.settings.ltCfg` in `app/config` (null = `LT_DEF`); `ltOf(s)` (WeakMap cache) feeds `trainOf().okLT`; students without `ltd` keep the old `s.lt` % rule. Template/import (`ltTpl*`, `ltImport*`, column aliases `LT_PART_AL`/`LT_MON_AL`), manual edit (`ltEdit*`), export (`ltExport`), 14 rule test cases in Cài đặt (`LT_CASES`, `ltCasesCard`). `toDocs` now merges `app/config` with `remoteCfg` to keep keys it does not manage. Old `crCond` was removed. |
| v28 | **HueLMS import and DS ĐẠT / CHƯA ĐẠT forms.** Subject tables per hạng: `LT_DEFS` (B = B số sàn per onl.md, B.AT = B số tự động 14/20/8/25/40/25/4, C1), stored as `S.settings.ltCfg={byHang,…}` with table B also copied to outer `ratio/mons` for v27 machines (`ltStored`, `ltCfgSave`). HueLMS file (5-row merged header, sheet `Worksheet`; sheet `Thông tin` is ignored) is read by `ltIsHuelms`/`ltHuelmsRows`/`ltMergeH` into `s.ltd[MON]={tot,st}` plus `ht`, `tdat`, `hn`, `ho`, `hAt`. Pass = HueLMS status Đạt AND total ≥ ratio×max; mismatches are flagged (`dif`). With both sources the newer one wins (`hAt` vs `gAt`). Forms are written with ExcelJS (`ltDs*`), A4 landscape, matching the user's templates. 24 rule test cases. |
| v29 | **Cross-module linking.** `maKey` strips everything but letters/digits from `maDK` (BC1 writes `79047-20260928000013`, DAT/Cabin/LT write `79047-20260928-000013`); used by `stuIdx`, `idConflict` (only when both keys are non-empty), `findStudent`. Section `GÁN KHOÁ KHI NHẬP`: the user must pick a BC1 course when importing DAT/Cabin/LT (`ckField`, `ckFind` = `findStudent(q,pool,cid)` filtered on the shared index, `ckCounts` cached in `ckMem`); DAT code → course in `S.dat.cfg.kc`; DAT's `maDK` is lookup-only (`maSoft`). DAT "Duyệt tất cả" (`datApproveAll`, `datAllScope`) only when every row of the course is Hoàn thành. Cabin panel per course with multi-select delete; `cabParseWb` reads header-less sheets; `rec.manLink` keeps manual links. LT rule adds ôn luyện > 0 for subjects with a test. BC1 `B.01` → `B.AT`. Rule test cases and "cần xác nhận" notes were removed. |
| v30 | **Exam statistics** (section `THỐNG KÊ KỲ SÁT HẠCH`, `exStatsCard` on `#exams` with state `EXS={y,v}`, `exStatsOne(e)` on each exam): per hạng via `exHangOf` (`hangOfGplx` of `r.gplx`, then student hạng, then `e.hang`), order `EX_HO`; pass/fail rate over đã thi, absent rate over đã thi + vắng. Cabin time cells stored as Excel datetime serials are read with `cabNumDay`/`cabTFmt` (fraction = time), and old stored strings are repaired in `cabEff`; the time column prefers "tổng thời gian". Skin 3 removed; `skinOf` now looks skins up by `n`. |
| v31 | **Approval for LT online and Cabin** (section `DUYỆT LT ONLINE & CABIN`): imports are review data; the student card reads snapshots `s.ltA={at,d}` (via `ltApp`, `ltOf(s,d)`) and `s.cabA` (via `cabApp`, built by `cabSnap`). `0` = user un-approved. Data stamped before `APPR_CUT` counts as approved and `apprMat` (in `afterLoad`) writes its snapshot. States `ltApState`/`cabApState`: none/new/ok; cabin column `ap`. The three approvals are independent. Skin numbers shown by list position (`skinNo`). LAN server: `auto_backup` thread writes `ngay-*.db` (keep 30) and `tuan-*.db` (keep 26) next to the startup backups (`du-lieu-*`, keep 20). |
| v32 | **QA pass by the AI team** (4 testers + code review). Fixes: `datLinkState` compares with `datVal(r)`; `ltApState` uses `ltSig` (only fields that affect `ltEval`, cached in `LTSIG`); deleting or relinking cabin rows sets `s.cabA=0`, `cabApp` returns pending when the approved record is gone or belongs to someone else (not while db data is still loading), a second cabin row for the same student is state `dup`; clearing LT details sets `s.ltA=0` and `ltApp` falls back to the % rule without `ltd`; Approve-all follows the current filter; `examStats` uses `exCount`; `bulkStep` only touches visible rows; `bc1Amb` flags ambiguous BC1 rows; `scanForm(…,strict)` checks loop pairs on upload. Text colours `--ok-t/--warn-t/--bad-t` with `tcol()` for light themes; `html[data-r631]` replaces the skin 6–8 `:is()` prefix; shared `kpi()`, `filePick()`, `needXlsx()`; caches `CABE` (cabEff, cleared by `cabDirty`), `cabRec`, `stuOfC` (stuIdx `bc`), `TRC` (trainOf, cleared in renderPage/save/rebuild). LAN backup writes `.tmp` then `os.replace`. |
| v33 | **DAT tool V6 merged into DUYỆT DAT** (source `Desktop\dattool\index_V6.html`): third source `src:'dat'` (DSPH; `dsrc`, `DFM`, NFC, `dHrs`), `dPt` rounds to seconds, plate keys `dPkey`/`dVget` (compare uses `dPn`), auto vehicle type `dMkPT`, `ovx` in `dBuild`, status order Lỗi first (Lỗi skipped by Approve-all, manual approve warns), guessed khoá/hạng, period filter (`DT.BY` shown vs `DT.BYF` full for approvals), Giáo viên / Đối sánh / per-hạng stats, `gmap`/`cmap`/`tolH`/`tolK` in `S.dat.cfg`. `datMigNE` moves nE 6→5 once (`nEv=33`) and saves only after a clean full load. Sidebar: Báo cáo thí sinh expands to LT / Cabin / DAT (`navCr`, `NAV_CR`); crTabs no longer has the Điều kiện group. |
| v34 | **Data by student, not by file; delete tools.** Section `XOÁ DỮ LIỆU THEO HỌC VIÊN & QUẢN LÝ DỮ LIỆU`: shared `delGuard`/`delBox` (counts, khoá, impact, tick "also clear approved result" default off, optional exam-step tick, `back`); delete one / marked / by course / all in DAT (`datDelAsk`, source choice, pairs (src,code) per course), Cabin (`cabDelIds`, `cabApFor` only the student's active row), LT (`ltDel*`, `LTU.marks`), exams (`exDelAsk`, row keys `exKeys`=sig#n, `setExamStep`, no exam left → step 7). Page `#dulieu` (`pgDulieu`, `DM_ALL`, card layout ≤600px). Semantics changed: `cabApp` keeps `s.cabA` when the approved row is gone (pending only if the row belongs to someone else), `cabApRelink` re-points `cabA.rec` after re-import, `ltApp` uses `s.ltA.d` even without `ltd`. DAT: no delete-by-file (history only, ≤200, no hd/pre when empty); re-import merges (`dRowSig`; changed rows ask first, default keep; `datImportFinish`); `dPars` drops duplicate session ids per source keeping the newest file; `datDocs` keeps chunk numbers per row in `WeakMap DCN` (set in `rebuild`) so deletes rewrite only touched `datsess` chunks. |
| 34.1–34.6 | **Continuous QA rounds.** 34.1: settings pages as `<details>` accordions (`acc*`, `S.settings.acc` per device), sidebar group "Cài đặt & dữ liệu" (`UI.sideOpen.sys`). 34.2–34.4: twins never auto-merged in Cabin (`cabFind`/`cabAmbRow`: ambiguous rows only re-match an unlinked record with identical t/nd/stt/file) and exams (`exOneNd`/`exSameRow`); search ranking `pqInfo`/`pqScore`/`pplRank` (exact accent/word first, scattered match D, address C last, never drops a former match); `hangLbl` shows B.AT as "B.01" everywhere incl. exports (stored value stays 'B.AT'); mobile buttons 36px; `restoreClean`; local multi-tab `lsWatch`/`LSX.stale`/`lsConflict`/`lsKnow`/`lsMergeBlobs`; odd values `cabOdd`/`x.odd`; `detectCloud` retries 3× and shows `dcFailScreen` (404/405 or the app's own HTML → local); `DB.inAuto` wraps automatic savers; `maFmt`; LAN `auto_backup` refreshes daily/weekly copies when `meta.ver` changes. **34.6: the cloud sync layer (cloudDb, save db branch, dbRedo, rebuild) was reverted to the 34.2 design** after 34.3–34.5's deferral/redo machinery kept causing data-loss bugs; only additions: `DB.lostRed` (rebuild while unsaved → red "Cần kiểm tra lại", never silent green), 10 s auto-retry only for network/5xx (`DB.errTr`), `beforeunload` while unsaved, `ok0()` blocks writes before the first successful load. Do not re-introduce deferred rebuilds without a design review. |
| v35 | **Exam final result per person + per-part backups.** `exPersons` (union-find of `personSearch`, then split by person + hạng `exHangOf`; cache `EXP`, cleared by `trainReset`/`exDirty`, not by `renderPage`) and `exFinal(p,upto)`: L/H/Đ (hạng A*: L/H, `exReq`) accumulate across exams within 1 year (`exYearAgo`), Mô phỏng ignored, existing pass never downgraded. `exCdAll`/`exCdSoon`/`exCdTarget` raise the student to step 9 (`examResult.cd`), never lower, skip `userStep` (only manual per-student step edits use `markUserStepHand`, which may create `{userStep:true}` without `examId`; `setCourseStep` keeps the old `markUserStep`; code reading results must check `examResult.examId`). Per-part undo is invalidated after 30 min or when the part's signature changes (`bkUndoOk`). Overview stats/KPIs/`examStats` count people (per-exam tables still count rows). Export `exSumXlsx`/`exSumXml`. `#dulieu` per-part backup/restore (`BK_PARTS`, `BK_STU`, `BK_SPEC`/`bkCheck`/`bkFix`, `bkApply`, `bk_only`, undo `BK_UNDO`); file `{app,kind:'part',part,ver,at,data}`. |
| v23 | **Full QA pass by the AI team**, about 45 fixes. Covers input validation (`isoOk`, `badDate`, `parseDate`, `normCccd`/`ccKey`), re-fetching records by id inside `onOk` (`goneMsg`), `noLink`, delete and restore confirmations, the 375px modal CSS, `openModal` double-click guard, nested confirm dialogs that return to the form, the "Chưa lưu được" sync status, and size-based roster chunks. |

Open items and ideas the user has raised:

- "Lý thuyết trực tuyến" import still uses the app's own template; add column aliases for the real HueLMS export when the user sends a sample file.
- A dedicated "Cần xác nhận" page that collects every ambiguous student match. For now these only appear as a dashboard alert.
- A possible future data source is the HueLMS online-theory site. The user must log in themselves; never type their password.
- Known limit: two people editing different students of the same course at the same moment can overwrite each other, because a course's roster is saved as whole docs. Per-student docs would fix this.
- Sample cabin files are in `C:\Users\Window\Desktop\cabin\K26C1008`. The import should give 32 students: 29 pass and 3 fail.

## AI team

The project defines an AI team in `.claude/`. `.assetsignore` keeps these files off the website.

- **Agents** live in `.claude/agents/`:
  - `phan-tich`: analysis and questions.
  - `thiet-ke`: UI.
  - `lap-trinh`: code.
  - `soat-code`: diff review, read-only.
  - `kiem-thu`: browser testing, read-only.
  - `ghi-chep`: secretary on Haiku for simple, low-risk jobs: writing `NHAT-KY-CAP-NHAT.md`, summaries, lookups, quick console-error sweeps. It edits only `.md` files, never code, and never commits or pushes. The user asked that simple jobs that do not affect the project go to Haiku.
- **Workflow:** the skill `/phat-trien` runs analyse → ask the user → build → review and test in parallel → fix → commit → ask before pushing.
- **Who edits:** only `lap-trinh` and `thiet-ke` edit `index.html`, and never at the same time.
- **Models (the user chose these):**
  - Opus: `lap-trinh` and `soat-code`, which do the hard work.
  - Sonnet: `phan-tich`, `thiet-ke` and `kiem-thu`.
  - Haiku: `ghi-chep`.
  - Small tweaks skip the full workflow. The lead makes the change and runs only `kiem-thu`.

## Working with this user

- Write to the user in Vietnamese, plainly, without jargon. They run a driving-school training office and are not a developer.
- Ask before you push to GitHub, because a push is a deploy. Asking is enough; after they confirm, push and check that the live site serves the new version.
- They want to be asked questions while a feature is being designed. When a rule is a business decision, such as how to match students, use AskUserQuestion with a recommended option.
- Follow the versioning rule in the Versioning section below: `vN` for new features, `'N.1'` for small tweaks.
- Several people use the app on phones, so test at 375px width.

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
- `may-chu-noi-bo/`: the LAN server for offices without Cloudflare (one server PC, several client PCs).
  - `server.py` is Python standard library only. It serves `index.html` and implements the same `/api/ping`, `/api/sync`, `/api/write` contract as `functions/api/[[path]].js`, on SQLite (`du-lieu/du-lieu.db`, backed up at every start). Keep the two servers in step when the API changes.
  - The shared password is in `du-lieu/mat-khau.txt` (created on first run). `du-lieu/` and `thu-vien/` are git-ignored; never commit them.
  - `--tai-thu-vien` downloads the CDN scripts into `thu-vien/`, and the server rewrites the page to use them when the LAN has no Internet.
  - Batch files: `CHAY-MAY-CHU.bat`, `MO-CONG-TUONG-LUA.bat` (firewall rule, needs admin), `TAI-THU-VIEN-DUNG-KHI-KHONG-CO-INTERNET.bat`. User guide: `HUONG-DAN.md`. `.assetsignore` keeps the folder off the Cloudflare site.
  - Tested over the PC's LAN IP with two browser tabs as clients: login, wrong password, live sync, restart persistence.

## Storage architecture (read before touching data code)

The global state `S` is persisted by `save()` in one of three modes, chosen in `initDb()`:

1. **`db` mode on claude.ai.** The page is published as a claude.ai artifact, and data goes to the artifact's database via `collection().onSnapshot` and `doc().set/delete`.
2. **`db` mode on Cloudflare.** `detectCloud()` pings `/api/ping`. If it answers, `cloudDb(api, pass)` returns an object with the same interface as the artifact database, backed by `/api/sync` (polling) and `/api/write`. The rest of the app cannot tell the two `db` modes apart.
3. **`local` mode.** Data goes to `localStorage` under the key `LS_KEY='tb_daotao_v1'`. BC1 copies and templates are stored separately under `LS_KEY+'_bc1'` and `LS_KEY+'_forms'`.

In both `db` modes, `toDocs(S)` splits state into documents keyed `collection/id`. The allowed collections are listed in `COLS`.

- **Document layout:**
  - Students are stored in size-limited chunks `roster/<courseId>-<n>` (`ROSTER_MAX`, at most 60 per chunk). `rosterStudents` still reads the old single-doc `roster/<courseId>` format, and the next save migrates it. After a release that changes the doc layout, tell the user to reload the app on every device.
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
- `DUYỆT CABIN` (`cab*` functions, state `S.cab`):
  - Parsing is done by `cabParseWb`, merging by `cabApply`, and the per-student effective values come from `cabEff`, where a manual override in `man` wins.
  - The standard-form export is `cabWriteForm`.
  - `trainOf()` reads the cabin result through `cabOfS(s)`, so it shows in phần III of the student card.
- `GIAO DIỆN 1–5` (CSS block plus `SKINS`, `setSkin` and `skinPop`; it now holds skins 1–9; skin 9 is glass, `backdrop-filter` only on the sidebar and topbar, floating layers use the solid `--solid`):
  - Skins 6–8 follow the 60-30-10 rule. 60% is the light base, 30% the second colour (`--sec`, used for the sidebar, headings, KPIs and the active tab), and 10% the accent, which goes only on primary buttons and key links. Button text on the accent uses `--acc-ink`. The user chose bright accents with dark text, and the skin keeps the user's light/dark mode.
  - Interaction motion must not force layout right after `renderPage`. Measure inside `requestAnimationFrame` and read all positions before writing any. The tab indicator once made tab switches 2× slower.
  - Decorative layers are `body::before` and `body::after`, and they animate only `transform` and `opacity`.
  - `[data-anim=off]` and `prefers-reduced-motion` turn them off.
  - Floating layers (table headers, dropdowns) must keep a solid background in translucent skins.
  - Don't override the per-step colours on progress bars.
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
- **User-facing change log:** `NHAT-KY-CAP-NHAT.md` is a plain-Vietnamese log for the user, newest version first. Add an entry with every release: what changed, what the user must do (for example reload every device), and known limits. The user asked for this. It is not served (`*.md` is in `.assetsignore`).
- **Deploy:** pushing to `main` on GitHub (`dangdoconghau/hau`) makes Cloudflare Workers Builds redeploy automatically.
- **claude.ai artifact:** the same `index.html` is also published as a claude.ai artifact. Republish it with the artifact tools, setting `base_version` to the live version.
- **Git tags:** pushing tags is blocked (403).

## Testing

There are no tests in the repo. Changes are verified with ad-hoc Node and Playwright scripts:

1. Load `index.html` from a local file or a local server. The app then runs in `local` mode.
2. Drive the UI, for example by importing a sample BC1 XML file.
3. Assert on the DOM or on `S`.

**On the user's Windows PC:**

- **No Node.** Serve the folder with `python -I -m http.server <port> --bind 127.0.0.1 --directory <repo>`, open it in the built-in browser pane, and drive the app with `javascript_tool`. Without a backend at `/api/ping` the app runs in `local` mode.
- **Seeding and cleanup.** `loadSample()` seeds demo data. Clear `localStorage` afterwards.
- **Phone typing.** Simulate Vietnamese IME input by dispatching `compositionstart`, then `input` events with `isComposing:true`, then `compositionend`.
- **Git.** Use `C:\Program Files\Git\cmd\git.exe`; its credentials are cached in Git Credential Manager. This PC has no default browser. If a push asks to sign in, run the push in the user's terminal with `-c credential.gitHubAuthModes=device -c credential.guiPrompt=false` and give them the device code.

Chromium and Playwright are preinstalled in the cloud session, so `require('playwright')` works. To test Cloudflare mode, run the Worker locally with `npx wrangler dev`, which uses a local D1 database. Set `APP_PASS` in `.dev.vars`. The repo has no `.gitignore`, so never commit `.dev.vars`.
