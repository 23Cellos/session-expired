# Strategy

## The chosen line

> Autofill remembers your password, phone, and mother's maiden name, but your session expired as you hit Submit — now retype those 800 words from memory, if you can remember them.

177 characters, 179 bytes in UTF-8 (measured with Python `len()` on the
string and on its UTF-8 encoding). One line, no trailing newline.

## Why it wins on the five criteria, in order

### 1. It rewrites the notice as one line of at most 199 characters

It names the expired session and the forced re-login directly ("your session
expired as you hit Submit — now retype…"), in a single line well inside the
199-character gate. Nothing about another subject: the whole line is the
expired-session notice rewritten.

### 2. The joke lands on its final words, and the setup does not telegraph it

The setup is a helpful, boring autofill inventory ("password, phone, and
mother's maiden name") — it reads as a reassurance and gives no hint that the
missing piece is your work. The expiry itself is buried mid-line at the worst
possible instant (the Submit click). The punchline is the last clause,
"…if you can remember them," with the emphasis on the final words: the sting
is not just retyping, it is that 800 words cannot be retyped verbatim from
memory at all.

### 3. The take is specific to this notice, not a stock gag

The asymmetry is the idea: the site's security theatre remembers invasive
identity trivia instantly (password, phone, mother's maiden name) while
forgetting the actual work you just produced in that same tab, at the exact
moment you submit it. Stock lines ("session expired, please log in again,
lol") or borrowed jokes about cookies and milk expiry do not reach this
contrast, and the closing impossibility ("if you can remember them") is not a
generic login complaint — it is about the unrecoverability of the lost text.

### 4. Every character is spent

- "phone" not "phone number": the trimmed draft of this line spent five
  characters on "number" for no gain, so they were cut.
- "now retype those" replaces the softer "enjoy retyping": the imperative
  lands the instruction immediately and the deictic "those" points at the
  specific lost text instead of gesturing at "it all."
- "800 words" is concrete where "your work" would be padding-adjacent: a
  number makes the loss measurable and recognizable.
- There is no restated "please log in again" and no explanation of the joke;
  the re-login is implied by "retype," which is what criterion 4 asks for.

### 5. It stings anyone who just lost work

Everyone who has filled a long form, application, or essay knows the exact
second: finished, click Submit, login screen. The laugh is the wince of
recognizing that you cannot reproduce 800 words you typed minutes ago — the
work is not merely inconvenient to redo, it is gone in its original form.

## Revision history

The first implemented version (156 characters) ended "…enjoy retyping 800
words from memory." It was tested locally (two runs, byte-identical output)
and then revised once: "phone number" → "phone", "enjoy retyping" →
"now retype those," and the closing clause ", if you can remember them" was
added to put the punchline on the final words. The revised line was re-tested
the same way (177 characters, deterministic).

## Rejected candidates and why they lost

All counts below were measured with Python (`len()` for characters,
UTF-8 encoding length for bytes).

| Candidate | Chars | Bytes | Why it lost |
| --- | ---: | ---: | --- |
| Your browser remembers every ad you clicked in 2019, but after 41 minutes of real work it has expired your session — please log in again to begin forgetting everything properly. | 177 | 179 | Good final phrase, but "please log in again" restates the notice (criterion 4) and "real work" is generic — no specific lost artifact to sting criterion 5. |
| After 47 questions about your childhood, your session expired on the submit button — congratulations, you're now qualified to retype your résumé from memory. | 157 | 161 | Specific, but only stings job-applicants; "congratulations, you're now qualified" explains the joke instead of landing it (criteria 2 and 4). |
| We kept your cart, your ads, and your dignity issues for three years, but the one tab with your unsaved life just expired — log in again. | 137 | 139 | Ends on the restated notice, so the punch never lands on the final words (criteria 2 and 4); "dignity issues" is vague padding. |
| For your security, we deleted your session at the exact second you clicked Submit, so save nothing, trust no one, and log in again like it was your idea. | 153 | 153 | Strong ending ("your idea"), but "For your security" telegraphs the corporate punchline up front and "save nothing, trust no one" is slogan padding (criteria 2 and 4). |
| Your one-time code is still valid, your session is not, and your unsaved essay just became a creative writing exercise: log in again and invent a new ending. | 157 | 157 | Clever, but "creative writing exercise" telegraphs the essay punchline early, and it only stings essay writers (criteria 2 and 5). |
| We remember your password, your address, and that houseplant you Googled at 3 a.m., yet we expired your session the second you hit Submit — enjoy retyping it all from memory. | 174 | 176 | The structural ancestor of the chosen line. Lost to it on economy and sting: the houseplant detail is charming but random, "address" is stock, and "it all" is vaguer than "800 words … if you can remember them." |
| Autosave is on, your session is expired, and your last hour of typing now exists only as a lesson in trust — log in again. | 122 | 124 | Shortest, but it restates both halves of the notice and burns the joke on "lesson in trust" mid-line, then trails off into "log in again" (criteria 2 and 4). |
| You weren't logged out; you were quietly forgotten mid-sentence, with your unsaved paragraph, your deadlines, and this login screen as witnesses. | 145 | 145 | Poetic, but the final words ("as witnesses") are the weakest beat, and it never actually asks the user to log in again, risking criterion 1. |
| Autofill knows your password, phone, and mother's maiden name, but forgot your 800 unsaved words the second you hit Submit — enjoy retyping them for a site that remembers who you are, never what you did. | 203 | 205 | Fails the gate outright: 203 characters exceeds the 199 maximum. Measured and discarded before any judging. |
| Welcome back: we recognized your device, your face, and your 2 a.m. searches at once, but expired your session mid-paragraph — log in again, stranger. | 150 | 152 | One-word punch ("stranger") is neat, but face recognition narrows the audience and "mid-paragraph" only stings writers (criterion 5). |
| Your session expired at the exact second you hit Submit, so wipe that form, that hour, and log in again as if you were never here. | 130 | 130 | Telegraphs the expiry in the first clause (criterion 2) and "wipe that form, that hour" is awkward imperative padding (criterion 4). |
| Autofill always remembers who you are; your expired session just forgot 800 words you typed over the last hour — retype them from memory. | 137 | 139 | Economical, but the abstract who-you-are/what-you-did parallelism is a generic aphorism; dropping the concrete maiden-name detail costs criterion 3 originality. |

## Polish round: new candidates tried against the current line

The current line was kept: five new candidates in new situations (bank
transfer, housing portal, resignation email, tax filing, flight check-in)
were drafted, polished, and measured with Python (`len()` for characters,
UTF-8 encoding length for bytes). Scores below are S = strong,
A = adequate, W = weak against the five criteria in order — (1) one line,
at most 199 characters; (2) joke lands on the final words; (3) a take no
other line would reach; (4) every character spent, no padding;
(5) stings anyone who just lost work to a login screen. The current line
scores S on all five; none of the new lines clearly beats it.

1. **Bank transfer** (183 chars, 185 bytes) — scores 1:S, 2:A, 3:A, 4:A, 5:W.
   > Your bank verified your face and PIN, then expired your session one tap before the $4,000 transfer sent — now re-enter the account number from memory, hopefully to the right stranger.

   "…right stranger" does land on the final words, but "from memory"
   telegraphs the wrong-payee risk early, recipient details in a bank are
   usually saved or retrievable (so the loss is anxiety, not unrecoverable
   work), and the sting only reaches people mid-transfer. Loses on
   criteria 3 and 5.

2. **Housing portal** (170 chars, 172 bytes) — scores 1:S, 2:S, 3:S, 4:A, 5:W.
   > The housing portal memorized your SSN, income, and eviction history, then expired your session at Submit — now retype 12 pages proving you're poor enough to deserve help.

   The closest rival. The proof-of-poverty paperwork is a genuinely
   specific take (criterion 3) and "…deserve help" lands well. It loses
   decisively on criterion 5: it only stings housing applicants, where the
   current line stings anyone who has lost a long form's worth of work,
   and the laugh risks landing on the applicant rather than the portal.
   At best a tie with the current line overall, not a clear win.

3. **Resignation email** (173 chars, 175 bytes) — scores 1:S, 2:S, 3:A, 4:A, 5:W.
   > You attached the files, named your boss, and wrote the bravest resignation of your life, then your session expired at Send — rewrite it from memory, more politely this time.

   "…more politely this time" is the best pure twist of the round, but
   the setup list and "of your life" carry padding (criterion 4) and the
   moment it stings — mid-resignation — is far narrower than losing any
   long piece of work (criterion 5).

4. **Tax filing** (178 chars, 180 bytes) — scores 1:S, 2:W, 3:A, 4:W, 5:A.
   > Tax software imported your W-2, bank routing, and 1099, then expired your session at File — now retype every deduction from memory, smaller each time, until the refund is honest.

   The imported-documents asymmetry is new, but the closing joke
   ("smaller each time, until the refund is honest") has to be decoded
   rather than landing (criterion 2), "smaller each time" is abstract
   padding where "800 words" is concrete (criterion 4), and receipts
   often survive elsewhere, so the loss is diffuse (criterion 5).

5. **Flight check-in** (192 chars, 194 bytes) — scores 1:S, 2:A, 3:A, 4:W, 5:W.
   > You entered your passport, seat choice, and meal preference, then your session expired two minutes before check-in closed — now re-enter it all from memory, while your gate boards without you.

   "…while your gate boards without you" is vivid, but announcing "two
   minutes before check-in closed" telegraphs the stakes up front
   (criterion 2), at 192 characters it is the least economical here
   (criterion 4), and a passport and itinerary are in your hand and inbox
   — retrievable, unlike 800 words typed from memory (criteria 3 and 5).
   It also only reaches travellers at a closing gate.

Honest comparison: candidates 2 and 3 match the current line on the
final-words timing, and candidate 2 at best ties it on specificity, but
every new candidate trades away the current line's decisive advantage —
a concrete, unrecoverable loss (800 words) that anyone filling a long
form recognizes. No candidate clearly beats the current line, so
`main.py` is unchanged.

The chosen line is the one candidate that keeps the concrete autofill
setup, the Submit-second timing, a specific unrecoverable loss (800 words),
and a punchline on the final words, while cutting the padding that the
first implemented version still carried.
