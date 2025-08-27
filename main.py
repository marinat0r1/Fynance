from database import init_db
from pipeline import process_prompt, DESKTOP_PATH

if __name__ == "__main__":
    # DB path on Desktop
    db_path = DESKTOP_PATH / "invoices.db"
    conn = init_db(str(db_path))

    # Example prompts
    prompts = [
        "Create an invoice for 5 laptops at $700 each, buyer: Alice Corp.",
        "Offer: 3 office chairs at €120 each to Beta LLC, notes: include 2-year warranty.",
        "Invoice for 12 widgets x 2 at £15, client: Gamma Industries, notes: delivery in 14 days.",
    ]

    for p in prompts:
        data, tpath, hpath = process_prompt(p, conn)
        print(f"\n✅ {data['doc_type']} {data['invoice_id']} generated")
        print(f"Buyer: {data['buyer']}, Total: {data['currency']}{data['total']:.2f}")
        print(f"Text: {tpath}")
        print(f"HTML: {hpath}")

    print(f"\nAll documents saved in: {DESKTOP_PATH}")
    print(f"Database: {DESKTOP_PATH / 'invoices.db'}")
