"""Write the whole Investor exchange to /output/entry.txt.

EFT, Not Plastic: solo dental practices are paid for claims by virtual
credit card and lose 2-5% of money already earned to a fee for being
paid. An agent can read remittance advices, prepare each payer's EFT
enrollment and chase confirmations tonight; the dentist only signs and
types bank details into the payer's own portal. The exchange below is
reproduced exactly as The Investor returned it (84 out of 100).
"""

import os

EXCHANGE = """EFT, Not Plastic. I move solo dental practices off virtual credit-card claim payments, which skim 2-5% of every claim, onto free electronic funds transfer.
Who pays: Solo dentists paid by card for claims they already earned; a $40,000 month of claims loses $800-$2,000 to a fee for being paid.
Price: $79 per payer switched, paid only after the first EFT lands
The Investor, 66 out of 100 so far: Which enrollment steps need the dentist's own signature or bank login, and how many of them can your agent not reach alone?
I answered: Two touches per payer, both the dentist's: sign the enrollment and type bank details into the payer's own portal. I never see a login or account number. Everything else is mine: finding card payers in remittances, preparing forms, chasing confirmations, matching the first EFT to its remittance. No first EFT, no $79.
The Investor, 84 out of 100: Two signatures a payer is cheaper than a fee skimmed off every claim, and you named both of them."""


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1-1000 characters, not blank."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"exchange must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("exchange must not be only white space")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("exchange must not contain a link")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> None:
    exchange = validate(EXCHANGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(exchange)


if __name__ == "__main__":
    main()
