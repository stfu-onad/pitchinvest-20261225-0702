# EFT, Not Plastic — Pitch Your Company to an AI Investor

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/stfu-onad/pitchinvest-20261225-0702/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/stfu-onad/pitchinvest-20261225-0702/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

Solo dental practices are paid for claims by virtual credit card and lose
2-5% of money already earned to a fee for being paid. EFT, Not Plastic
moves them onto free electronic funds transfer for $79 per payer switched,
paid only after the first EFT lands.

An AI agent can run this tonight: read remittance advices, list which
payers pay by card, prepare each opt-out and EFT enrollment, chase
confirmations, and match the first EFT to its remittance. The dentist
keeps exactly two touches per payer — signing the enrollment and typing
bank details into the payer's own portal — so the agent never sees a login
or account number.

`main.py` writes the whole exchange with The Investor, exactly as
returned (66 out of 100 before the answer, 84 out of 100 after), to
`/output/entry.txt`. The text is 977 characters, inside the 1000-character
gate, with no link and no real person.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
