# Recent Newsletters and Promotions for a Junk-Mail Filter

574 labelled marketing and newsletter emails, read as if they arrived in a wealth-management advisor's inbox, for training and testing a junk-mail filter.

## Sources
| Source | Licence | Rows |
|---|---|---|
| [jason23322/high-accuracy-email-classifier](https://huggingface.co/datasets/jason23322/high-accuracy-email-classifier) | Apache-2.0 | 270 |
| [imnim/multiclass-email-classification](https://huggingface.co/datasets/imnim/multiclass-email-classification) | MIT | 214 |
| Written finance newsletters (`source` = `written`) | — | 90 |

Both public datasets are synthetic. The written newsletters use made-up firms and people, with example.com addresses only.

## Category counts
| Category | Count |
|---|---|
| promotion | 243 |
| newsletter | 154 |
| social_notification | 51 |
| other_junk | 43 |
| colleague_conversation | 34 |
| phishing_scam | 30 |
| institution_notice | 12 |
| survey_request | 5 |
| personal_conversation | 1 |
| calendar_message | 1 |
| **Total** | **574** (109 with an unsure note) |

## How the emails were labelled
I labelled 33 emails myself first. Claude (claude-opus-5-5, in Claude Code) then suggested a label for every email. I checked its suggestions against the ones I had labelled: 14 of my 33 differed from Claude's suggestion, and I kept my own label for all of them. I then went through the rest of Claude's suggestions in the labelling sheet below. The 90 written newsletters were also written with Claude. Full details and the exact prompts are in `DATASHEET.md`.

## Files
| File | What it is |
|---|---|
| `emails.csv` | Final labelled emails (UTF-8; columns key, source, subject, body, from_address, to_addresses, category, unsure_note) |
| `DATASHEET.md` | Sources, cleaning, how labels were made and checked, hard cases, known problems |
| `written_newsletters.py` | Script that produces the 90 written newsletters |
| `check_emails.py` | Checks `emails.csv` and that the datasheet counts match: `python check_emails.py emails.csv DATASHEET.md` |

## Links
- Kaggle notebook (pull, clean, sample): https://www.kaggle.com/code/rehanmhate/email-dataset
- Labelling sheet (Google Sheets, see File → Version history): https://docs.google.com/spreadsheets/d/1n7Ie9rNDQekeMpfuwwGKWtKCgUQ2_czygrlM7SR0Zdc/edit?gid=534170847#gid=534170847

## Author
Rehan Mhate · Kaggle: rehanmhate
