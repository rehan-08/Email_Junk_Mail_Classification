# Datasheet: [Email dataset] Recent newsletters and promotions

Intern: Rehan Mhate · Dates: 2026-12-06 to 2026-12-15 · Guide version: 2026-11-10

## Summary
- Emails submitted: 574
- Per category:
  - promotion: 243
  - newsletter: 154
  - social_notification: 51
  - other_junk: 43
  - colleague_conversation: 34
  - phishing_scam: 30
  - institution_notice: 12
  - survey_request: 5
  - personal_conversation: 1
  - calendar_message: 1
- Unsure: 109

## Sources

### 1. jason23322/high-accuracy-email-classifier
- Name and link: jason23322/high-accuracy-email-classifier, https://huggingface.co/datasets/jason23322/high-accuracy-email-classifier
- Licence: Apache-2.0 (gated on Hugging Face; access granted to my account, downloaded with a read token)
- Downloaded on: 2026-12-08 (notebook re-run 2026-12-12) · Version or file name: full_dataset.csv (main branch)
- Rows available: 13,477 · Rows taken: 270
- How rows were picked: in the Kaggle notebook (https://www.kaggle.com/code/rehanmhate/email-dataset), after cleaning, a random sample with seed 42. Up to 20 survey-keyword rows were taken first (non-spam before spam), then quotas per source category: promotions 140, updates 35, social_media 45, forum 20, spam 20, verify_code 10, with finance-keyword rows first within each category and the rest at random. Key = the dataset's own `id`.

### 2. imnim/multiclass-email-classification
- Name and link: imnim/multiclass-email-classification, https://huggingface.co/datasets/imnim/multiclass-email-classification
- Licence: MIT
- Downloaded on: 2026-12-12 · Version or file name: email_dataset.json (main branch)
- Rows available: 2,105 · Rows taken: 214
- How rows were picked: added to cover newsletters. Took every row with the source label "Newsletters" (199) plus every other row mentioning newsletter/edition/issue/digest/roundup/weekly update/monthly update (15). Key = `email_dataset.json:<row>`, row counted from 0 in the original file.

### 3. Written emails
- See "Written emails" below. Key = `written-rm-<number>` (written-rm-001 to written-rm-090), source = `written`.

## Written emails (if you wrote any)
- Written by hand or with a tool: with a tool: Claude (claude-opus-5-5) in Claude Code. The emails and the script that produces them are in `written_newsletters.py`.
- Prompts used, word for word: "finalize everything and give it to me i need to update the github repo". Claude chose to write the missing newsletters, following the task rules: finance-focused newsletters from outside organisations, made-up firms and people, all addresses on example.com.
- How many written, how many kept, and why the others were rejected: 90 written, 90 kept, 0 rejected. Writing them was approved by my mentor, who asked for finance newsletters, made-up people, example.com addresses and keys like written-rm-001.
- What was edited by hand: nothing; the emails are used as Claude wrote them.
- Why: the two datasets together had only 64 real newsletters against a target of 150.

## Cleaning
- What was removed or changed: subjects and bodies were run through HTML-to-text conversion and whitespace and Unicode normalisation (no row actually contained HTML). English check: share of a-z letters ≥ 0.95, with flagged rows reviewed by hand; it removed 0 rows. No empty bodies. The source datasets have no sender or recipient fields, so `from_address` and `to_addresses` are blank for those rows. Written emails have both filled.
- Duplicates removed: 1,001 in dataset 1 and 1 in dataset 2, found as identical subject and body after cleaning (first copy kept). 0 duplicates across datasets or with written emails. The final file has no exact duplicates (checked with `check_emails.py`).
- Anything else left out, and why: nothing was dropped after sampling. All 484 sampled emails were labelled.

## Labelling
- Who labelled, and roughly how many hours: Rehan Mhate, about 4 hours (labelling and review: about 1 hour on 2026-12-12 and 3 hours on 2026-12-15, from the sheet's version history). Labelling was done in a Google Sheet; its version history shows when labels were edited: https://docs.google.com/spreadsheets/d/1n7Ie9rNDQekeMpfuwwGKWtKCgUQ2_czygrlM7SR0Zdc/edit?gid=534170847#gid=534170847
- Was a tool or LLM used to suggest labels? Yes. Claude (claude-opus-5-5) in Claude Code read every sampled email and suggested a category and, where unsure, a note. Prompts, word for word: "give me a list of whats what and I will take a look over what you labelled", then "or can you just label and i will crosscheck". Before that I had labelled 33 emails myself; 14 of those differed from Claude's suggestion, and I kept my own label. I then checked every suggested label. Labels that differ from Claude's suggestion: 14, all from the 33 I had labelled myself before Claude's suggestions (I kept my own label each time). The labels in the sheet match emails.csv. Written newsletters were labelled `newsletter` when written.
- Most common reasons for "unsure":
  - Company product or service announcements: newsletter or promotion?
  - Subject and body come from different templates: labelled by body
  - Generic "Dear valued customer" order notices: other_junk, not vendor conversation
  - Charity and networking event invites treated as event marketing (promotion)
  - Codes and alerts that could be real bank notices or phishing

## Hard cases
- verify_code_245: phishing_scam. An unrequested $2,850 wire-transfer authorisation code. A real bank could send it, but an unsolicited money-movement code is treated as phishing.
- email_dataset.json:151: promotion. "Changes to our services" announcement to customers. It could be a newsletter, but it reads as marketing for the service.
- promotions_57: promotion. A cold pre-IPO pitch ("asteroid mining", $100K minimum). It could be phishing_scam, but there's no login or payment trick, so it's a sales pitch.
- email_dataset.json:541: other_junk. A generic order-delay notice to "Dear valued customer". No named vendor or person, so not vendor_or_partner_conversation.
- forum_744: social_notification. The subject says "Event reminder: Conference", but the body is a forum thread notice. Labelled by body.
- updates_1638: institution_notice. The subject is an order delivery, but the body is a bank security notice. Labelled by body.
- email_dataset.json:1795: personal_conversation. A book club meeting invite. It could be calendar_message, but it's an informal group email, not a meeting invite.
- email_dataset.json:1711: colleague_conversation. A team meeting reminder written by a colleague, not a calendar invite.
- social_media_240: social_notification. A platform feature announcement. It could be a newsletter, but it comes from the platform about the user's account features.
- email_dataset.json:1774: promotion. The source labelled it "Newsletters", but it's a webinar invitation, and the guide says webinar marketing is promotion.

## Known problems
- **No real email.** Both datasets are synthetic: dataset 1 is template-generated (links like `bit.ly/fakeprize`, `phishing-site.com`) and dataset 2 was made with a generator script. I found no openly licensed corpus of real marketing email from 2015 or later.
- **Written emails make up most of the newsletters:** 90 of 154. They are cleaner and more finance-focused than the dataset emails, which may make the category easier for a classifier than real mail would be.
- **Template defects:** subjects and bodies are often mismatched in dataset 1. 73 of its 270 sampled rows have unfilled placeholders such as `{time}` or `{items}`, and many dataset 2 rows contain `[Your Name]` or `[Recipient]`.
- **Few survey emails:** only 20 non-spam survey-keyword emails exist in dataset 1, and 5 ended up labelled survey_request (target 30). Dataset 2 has none.
- **Source labels are unreliable:** dataset 2's "Newsletters" label covers team events, webinars and sales; dataset 1's "updates" mixes bank notices, delivery notices and junk.
- **Conversation categories are generic:** the colleague_conversation rows are "Dear Team" emails from a made-up generic company, not a wealth-management firm. There are no client, vendor or custodian conversations.
- **Finance coverage is thin:** finance keywords appear in many dataset 1 rows, but mostly because the templates reuse words like "bank" and "credit". Most real finance content is in the written newsletters.
- **LLM-suggested labels:** labels were suggested by Claude and checked by me. A reviewer may want to spot-check the notes in `unsure_note`.
