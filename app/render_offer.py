# render_offer.py
from docx import Document
from docx.shared import Pt
from pathlib import Path
from offer_schema import OfferSchema


def render_offer_docx(offer: OfferSchema, save_path: str) -> str:
    """
    Render the OfferSchema into a nicely formatted Word document.
    """
    doc = Document()

    # Header (client + provider)
    doc.add_paragraph(
        f"{offer.client_name}\n{offer.client_address}\n\n{offer.provider_name}"
    )

    # Proposal details
    doc.add_paragraph(f"\nProposal dated {offer.proposal_date}")
    doc.add_paragraph(f"Regarding {offer.subject}\n")

    # Greeting + intro
    doc.add_paragraph(offer.greeting)
    doc.add_paragraph(offer.introduction)

    # Scope of Services
    doc.add_heading("Scope of Services", level=1)
    for s in offer.scope_of_services:
        doc.add_heading(s.category, level=2)
        for d in s.details:
            doc.add_paragraph(f"• {d}")

    # Inclusions
    doc.add_heading("Inclusions", level=1)
    for inc in offer.inclusions:
        doc.add_paragraph(f"• {inc}")

    # Pricing
    doc.add_heading("Pricing", level=1)
    for p in offer.pricing:
        doc.add_paragraph(f"{p.name}: Starting {p.start_date} — {p.price:.2f} €")
        if p.notes:
            doc.add_paragraph(f"   Note: {p.notes}")

    # Legal notes
    if offer.legal_notes:
        doc.add_heading("Legal Notes", level=1)
        doc.add_paragraph(offer.legal_notes)

    # Closing
    doc.add_paragraph("\n" + offer.closing)
    doc.add_paragraph(offer.signature)

    # Validity
    doc.add_paragraph(f"\nThis proposal is valid until {offer.validity}.")

    # Save file
    doc.save(save_path)
    return save_path
