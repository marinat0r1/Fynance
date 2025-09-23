from fastapi import FastAPI
from .api import offers

app = FastAPI(
    title="Fynance Service",
    description="API for generating structured offers from prompts",
    version="0.1.0",
)

# Routers
app.include_router(offers.router, prefix="/offers", tags=["offers"])


@app.get("/")
async def root():
    return {"message": "Welcome to Fynance Service API"}


if __name__ == "__main__":

    from pipeline import process_prompt, DESKTOP_PATH
    from update_offer import update_offer
    from render_offer import render_offer_docx

    print("💡 Welcome to the Interactive Offer Generator")

    # Step 1: Initial prompt
    user_prompt = input("Describe your offer request:\n> ")
    offer, jpath, dpath = process_prompt(user_prompt)

    print(f"\n✅ Initial draft saved: {jpath} and {dpath}")
    print("Placeholders {{...}} mark missing fields.\n")

    # Step 2: Iterative refinement
    while True:
        next_action = input("Add missing info or type 'done' to finish:\n> ").strip()
        if next_action.lower() == "done":
            print("🎉 Offer completed.")
            break

        # Update offer with new info
        offer = update_offer(offer, next_action)

        # Save updated files
        base = dpath.replace(".docx", "_updated.docx")
        render_offer_docx(offer, base)
        with open(jpath, "w", encoding="utf-8") as f:
            f.write(offer.to_json())

        print(f"🔄 Updated offer saved: {jpath} and {base}")
