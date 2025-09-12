# main.py
from pipeline import process_prompt, DESKTOP_PATH

if __name__ == "__main__":
    prompts = [
        "Generate an offer for janitorial services at CaixaBank, Neue Mainzer Str. 66-68, 60311 Frankfurt am Main."
    ]

    for p in prompts:
        data, jpath, dpath = process_prompt(p)
        print(f"\n✅ Offer generated for {data.client_name}")
        print(f"Saved JSON: {jpath}")
        print(f"Saved DOCX: {dpath}")

    print(f"\nAll offers saved in: {DESKTOP_PATH}")
