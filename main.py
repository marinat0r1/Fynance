from pipeline import process_prompt, DESKTOP_PATH

if __name__ == "__main__":
    prompts = ["Generate an offer for janitorial services at a made-up company."]

    for p in prompts:
        data, jpath = process_prompt(p)
        print(f"\n✅ Offer generated for {data.client_name}")
        print(f"Saved JSON: {jpath}")

    print(f"\nAll offers saved in: {DESKTOP_PATH}")
