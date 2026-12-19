# n8n Automation sharktank workflow

# Shark Tank AI Judge

An n8n automation that turns a simple web form into a mini "Shark Tank" pitch competition. Founders submit their project idea, three AI "sharks" score it, and the founder receives an email with the verdict: **Funding**, **Offer**, or **Rejected**.

## How it works

1. A founder fills in the pitch form (name, email, framework, project idea).
2. The submission is saved as a new row in a Google Sheet.
3. Three AI judges score the pitch from 0 to 100, each from a different angle.
4. The scores are averaged into a final score.
5. The workflow routes the result and sends a personalised Gmail message to the founder.

## The judges

| Judge | Focus | Extra output |
|---|---|---|
| Funding Shark | Business viability, revenue potential, risk | Funding amount, equity %, outright offer price |
| Senior Dev Shark | Technical feasibility, chosen framework, scalability | Technical opinion |
| Marketing Shark | Market demand, audience, competition | Market-fit suggestion |

Every judge also returns a short, funny roast. All judges run on Groq (`openai/gpt-oss-120b`) and return structured JSON through an output parser, so results are consistent.

## Verdict logic

The final score is the rounded average of the three judge scores.

| Final score | Verdict | Email sent |
|---|---|---|
| 75 or higher | Funding | Funding deal with amount and equity |
| 50 to 74 | Offer | Offer to buy the idea outright |
| Below 50 | Reject | Rejection with feedback |

Thresholds can be changed in the `Final Score` code node.

## Workflow overview

```
Form Trigger
   -> Google Sheets (append row)
   -> Funding Shark -> Senior Dev Shark -> Marketing Shark
   -> Final Score (Code)
   -> Switch: Funding / Offer / Reject
        -> Email Funding
        -> Email Offer
        -> Email Rejection
```

## Tech stack

- [n8n](https://n8n.io) for workflow automation
- n8n Form Trigger for pitch submission
- Google Sheets to store submissions
- Groq LLM with LangChain Agent and Structured Output Parser nodes
- Gmail (OAuth2) to send results

## Form fields

| Field | Description |
|---|---|
| `name` | Founder name |
| `mail` | Email address that receives the verdict |
| `frame work` | Tech stack used for the project |
| `project idea` | Description of the idea (textarea) |

## Setup

1. Import the workflow into your n8n instance.
2. Create credentials and attach them to the nodes:
   - **Google Sheets OAuth2** on `Append row in sheet`
   - **Groq API** on `Groq Funding`, `Groq Senior Dev`, `Groq Marketing`
   - **Gmail OAuth2** on `Email Funding`, `Email Offer`, `Email Rejection`
3. In your Google Sheet, add the column headers `name`, `mail`, `frame work`, `project idea`. The append node maps form fields to columns by header name.
4. Select your own spreadsheet in `Append row in sheet`.
5. Activate the workflow and share the form URL with participants.

## Testing

Submit the form with sample data and check the execution and your inbox.

| Scenario | Example idea | Expected result |
|---|---|---|
| Weak pitch | "An app that does something" | Reject |
| Solid pitch | AI crop-disease detection app sold to agricultural co-ops | Offer or Funding |

Use your own email address in the `mail` field while testing, because real emails are sent.

## Notes and limitations

- Judges run one after another, so a result takes a little longer than a parallel setup.
- AI scores can vary slightly between runs.
- Each submission adds a row to the sheet and sends a real email.

## Possible improvements

- Make the `mail` field required and validate the format.
- Run the three judges in parallel.
- Add a leaderboard sheet ranking the best projects.
- Send results to Slack or Discord as well.

## License

MIT
