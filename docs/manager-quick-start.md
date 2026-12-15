# Seat Belt Sourcing Committee Cockpit — Quick Start for Managers

Address: **http://<server>:8031/** (replace with the address you were given)

## 1. First login

**Sourcing admin (Xiangwei Chen)** — the only account with a password. Click **Log in** (top right), enter your email, then the password field appears: enter the initial password you received. Afterwards click your name → **Change password**.

**Managers (Carrie Wang, William Shorter, Eric Wu, Fei Chen) and everyone else** — no password at all:

1. Click **Log in → Register**. Enter your name and company email (@zf.com or @zf-lifetec.com). Done — you are logged in as *User*.
2. Next time, click **Log in**, type your email, press Enter. That is the whole login.
3. Managers: tell the Sourcing admin once. He opens **Accounts** and changes your role to **Manager**; it takes effect immediately.

Password rules (admins only): at least 6 characters, not your email address, at least 4 different characters.

## 2. What each role can do

| | User | Manager | Sourcing admin |
| --- | --- | --- | --- |
| View cases, download files, export Excel | ✓ | ✓ | ✓ |
| Submit a case registration | ✓ | ✓ | ✓ |
| Report progress on a follow-up (with attachment) | ✓ | ✓ | ✓ |
| Edit the Case Comments (background) of a case | own cases | ✓ | ✓ |
| Edit the registration details of a Pending case (Edit Registration) | own cases | ✓ (Edit Case) | ✓ (Edit Case) |
| Confirm / return registrations (Approval page) | | ✓ | ✓ |
| Edit cases, record decisions and follow-ups | | ✓ | ✓ |
| Send reminders, approve / reject follow-up feedback | | ✓ | ✓ |
| Upload / remove case presentation files | own Pending cases | ✓ | ✓ |
| Exchange rates, registration deadline, reminder settings | | | ✓ |
| Accounts page: roles, disable, reset password, which cases' follow-up feedback emails each Manager gets | | | ✓ |

Viewing does not require login. Submitting does.

## 3. Weekly routine for a Manager

**Before the meeting (Approval page)**
- Each new registration shows the part numbers, bundle spend, commercial data and uploaded files.
- **Confirm** registers it as a case for the requested Wednesday. **Return** sends it back to the submitter with your reason (required).
- A yellow "Late registration" banner means the buyer registered after the Monday 23:59 deadline and gave a reason; confirming approves the exception.
- **Dashboard → Agenda** exports the week's agenda as Excel (same layout as the committee template).

**After the meeting (case page → Edit)**
- Set **Sourcing Decision** (Approved / Approved with conditions / Rejected). Any decision other than Pending needs the **Sourcing Presentation Link**.
- Add **follow-up tasks**: task, owner, the owner's **function** (Purchasing, Supplier Quality, Engineering …; a person has one function — change it once and all of that owner's tasks follow, and it fills in by itself for an owner who already has one), due date, free-text **tags**, and the owner's email (required for open tasks — that is where reminders go). Categories (CQA, Volume, Technical, Timing, Supplier strategy, BPG, Saving, Further VAVE) are derived automatically from the task text and tags — no boxes to tick.
- A presentation **file** on the case counts as the Sourcing Presentation — the link is then optional. You can add or remove files while editing; your other changes stay in the form until **Save Changes**.
- If anything is missing, the page lists **all** missing points at once.
- The Sourcing admin can move a case to another committee week (Edit → *Committee week*).
- Sourcing admin, home page: the upload card has **Meeting minutes** (weekly Excel → cases) and **Presentations** (PDF / PPT → matched to their case by SWAT number, part number or week folder + case #; **Attach all matched** does them in one go).
- Presentations: **Add files** uploads from your PC; **Attach from server** picks a file the Sourcing admin already placed in the server folder (no upload needed).
- **Save Changes**. **Dashboard → Minutes** exports the minutes plus an Actions sheet.

**Follow-ups page**
- Open and overdue tasks across all cases. Filter by status, year, category, function, owner, **region** (the case's Region: AP, EU, NA or CLS) or **due date** (no due date, past due date; by calendar week — due this week, due next week; or by days from today — due in 7 days, due in 8–14 days. Each option shows its dates).
- Owners are shown by full name: the account name when the owner is a registered email, otherwise the name read from the email (andreas.huber1@… → Andreas Huber). Reminders still go to the email.
- Click **n overdue** or **n feedback to approve** in the summary line at the top: the Database lists just those cases (your Follow-ups filters carry over; ✕ on the label shows all cases again). Opening a case from that list shows those tasks expanded, with **Approve / Reject** right there.
- **Edit** on a row changes that one task in place — no need to open the case.
- To change only the due date, click the date (or **Set date**) in the Due column — here or in the case's follow-up table — pick a date and **Save**. Clearing it removes the due date.
- Anyone can post progress on a task (text + attachment, e.g. an Outlook .msg). You get "n feedback to approve": **Approve** closes the task, **Reject** needs a remark and keeps it open.
- **Who gets the feedback email** (v3 Phase-59): not every Manager any more. On **Accounts**, the Sourcing admin ticks for each Manager the cases they look after under **Follow-up feedback emails** — AP / EU / NA / CLS cases (by the case Region; a case with several regions counts for each), **Family cases** (Family Case = Yes at registration; cases imported from Excel have no answer) or **All cases**. The email goes to everyone whose ticks match the case; if nobody matches, it goes to the Sourcing admins. Every Manager can still approve or reject on the case page. Reminder emails are not affected.
- Closing the last open task closes the case and asks for the **Final PPT / Supporting Document**: paste the link, or attach the file right there (PowerPoint, PDF, Excel, Word or Outlook .msg / .eml — e.g. the meeting minutes or the email confirming the closure). If the feedback you approve already has an attachment, that counts too.
- **Send reminder** sends a manual reminder to the owner. Until IT connects the mail relay, reminders are logged as "skipped" and nothing is sent — chase by email meanwhile.

## 4. Messages you may see

| Message | Meaning / what to do |
| --- | --- |
| Use your company email address (@zf.com or @zf-lifetec.com) | Only company addresses can register |
| An account with this email already exists | Just log in with the email |
| No account with this email yet — register first | Switch to the Register tab, enter name + email |
| This is a Sourcing admin account — enter the password | Admin accounts are the only ones with a password |
| Wrong email or password | Admins only; after 5 failures in 15 minutes the login is locked for 5 minutes |
| This account is disabled | Ask the Sourcing admin to re-enable it |
| Please fill in Project, Sourcing Type and Recommended Supplier for every part number row | Each part number row needs its own project, type and supplier |
| Please enter the bundle Peak Year Spend and Lifetime Spend | One total for the whole registration, both must be above 0 |
| Lifetime Spend is above 3 Mio EUR — a BPG must be available | Answer BPG = Yes, otherwise the case cannot be registered |
| A Level 2 case requires an available FRA | The Lifetime Spend is €1,500,000 or more (Level 2) — answer FRA = Yes |
| Registration for the … meeting closed on … | Deadline passed: pick the next Wednesday, or tick "Request an exception" and give a reason |
| A Sourcing Decision cannot be saved without the Sourcing Presentation Link | Paste the SharePoint / OneDrive link of the presentation first |
| Follow-up task n: enter a valid "Send reminder to" email | Every open task needs an owner email |
| Keep at least one active Sourcing admin | Promote someone else to admin before demoting or disabling the last one |
| This needs the Manager role | Your account is still *User* — ask the Sourcing admin |

## 5. Good to know

- Login stays valid for 7 days; logging out ends it. Only Sourcing admins have a password; promoting someone to admin issues a temporary password shown once on the Accounts page.
- Uploaded files are renamed automatically to `YYYY.MM.DD Project Part-description PN, Supplier.ext`; the original name is still shown ("uploaded as …").
- Amounts are stored in EUR. USD / CNY entries are converted with the OP rate shown at the top of the Submit page (the Sourcing admin changes it there with **Edit**); the entered amount stays visible. The registration deadline card next to it works the same way.
- Week numbers are ISO calendar weeks (KW).
- **Bring back to review** (case page, latest meeting record, anyone logged in): registers the case again for a committee meeting with everything from its last registration already filled in — update what changed (price, supplier), pick the meeting date, attach the presentation files and submit; it is confirmed on the Approval page as usual. When it is confirmed, the follow-up actions that are still open move to the new meeting record (marked "from 2026-KWxx"); closed ones stay where they were, and the old record notes where the open ones went.
- **Split case** (case page, Manager, latest meeting record with two or more part numbers): tick the part numbers that need their own decision (e.g. the NA ones while the EU ones are approved), choose the new case's Region and enter both cases' Peak Year / Lifetime Spend (the remaining amounts fill in as total minus the new case's). The ticked part numbers become a new case with the same number plus a suffix (`B/2026/00135-2`) in the same meeting week, Pending, with the same registration details; follow-up actions and files stay on the original. Both case pages link to each other.
- **Registration drafts**: on the Submit page, **Save draft** keeps a half-filled registration; it is listed under **My drafts** at the top of the form — **Open** fills it back, **Delete** removes it. Leaving the page without saving keeps the entries too: coming back asks **Restore / Discard**. Drafts stay in that browser on that computer only (nothing goes to the server until you submit), are separate per account, and are removed after 60 days without saving or once submitted. Attached files are not kept in a draft — attach them again before submitting.
- **Decision Level** is set from the bundle Lifetime Spend in EUR (BU Sourcing Meeting thresholds): €1,500,000 and above → Level 2, €750,000 to below €1,500,000 → Level 3, below €750,000 → Level 4. The submitter does not choose it. On Edit Case it follows the Lifetime Spend when the amount changes; only the Sourcing admin can choose a different level (for an exception), and the page notes when the level differs from the thresholds.
- **Case Comments** on the case page hold the background for the committee (e.g. "No tooling budget available. CO current supplier Getac."), apart from the Sourcing Decision and the Committee Discussion. The person who registered the case, Managers and the Sourcing admin can edit them at any time with "Edit comments"; they are saved on their own, not with Edit Case.
- **Edit Registration** (v3 Phase-57): while a case is still **Pending**, the person who registered it can change the registration details on the latest meeting record — part number rows (supplier, prices, tooling, volumes), bundle spend, Region, Product Family, Cluster, Parent PF, Part Family Code, Presenter and the commercial answers (e.g. the amortization plan). The Sourcing Decision, the Committee Discussion, the follow-up actions, the links, the meeting week and the Commodity stay as they are. The Decision Level follows a changed Lifetime Spend. The edited registration must still meet the registration page rules (prices, Tooling Payment, Project / Sourcing Type / Supplier on every row, bundle spend above 0, BPG / FRA answers). Once a decision is recorded, only Managers and the Sourcing admin can change the case (Edit Case).
- **Update the presentation** (v3 Phase-58): on the same conditions (own case, Pending, latest meeting record) the person who registered it can **Add files** and **Remove** files under Sourcing Presentation Files on the case page — add the new version, then remove the old one. Files are saved right away. The Final PPT / Supporting Document and **Attach from server** stay with Managers and the Sourcing admin.
- **Import weekly committee Excel** (Home page, Sourcing admin only): drop the week's Agenda or Meeting Minutes files, or pick a stored historical file from the "Stored weekly files" dropdown ("Add all not yet imported" loads the whole 2025–2026 history in one go), tick the ones to import, press Import. The meeting date comes from the file name (KW39 23.09.2026); a file without a date asks for it. Importing the same week again replaces what was imported before. Imported cases show "Imported from …" and the original decision wording on the case page.
