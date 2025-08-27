from html import escape
from typing import Dict


def render_text(data: Dict) -> str:
    lines = [
        f"{data['doc_type']}: {data['invoice_id']}",
        f"Date: {data['date']}",
        f"Buyer: {data['buyer']}",
        "",
        "Items:",
    ]
    for it in data.get("items", []):
        lines.append(
            f" - {it['name']} x{it['qty']} @ {data['currency']}{it['unit_price']:.2f} => {data['currency']}{it['total']:.2f}"
        )

    lines += [
        "",
        f"Subtotal: {data['currency']}{data['subtotal']:.2f}",
        f"Total: {data['currency']}{data['total']:.2f}",
    ]

    if data.get("notes"):
        lines += ["", "Notes:", data.get("notes")]

    lines += ["", "Original prompt:", data.get("original_prompt", "")]
    return "\n".join(lines)


def render_html(data: Dict) -> str:
    rows = ""
    for it in data.get("items", []):
        rows += f"<tr><td>{escape(it['name'])}</td><td style='text-align:center'>{it['qty']}</td><td style='text-align:right'>{data['currency']}{it['unit_price']:.2f}</td><td style='text-align:right'>{data['currency']}{it['total']:.2f}</td></tr>\n"

    html = f"""<!doctype html>
    <html>
    <head><meta charset='utf-8'><title>{escape(data['doc_type'])} {escape(data['invoice_id'])}</title>
    <style>
    body{{font-family: Arial, Helvetica, sans-serif; margin:20px;}}
    table{{width:100%; border-collapse: collapse;}}
    th, td{{padding:8px; border-bottom:1px solid #ddd;}}
    .total-row td{{font-weight:bold; border-top:2px solid #333;}}
    </style>
    </head>
    <body>
    <div>
    <h2>{escape(data['doc_type'])}</h2>
    <div><strong>ID:</strong> {escape(data['invoice_id'])} &nbsp; <strong>Date:</strong> {escape(data['date'])}</div>
    </div>
    <hr/>
    <h4>Buyer</h4>
    <div>{escape(data.get('buyer', ''))}</div>
    <h4>Items</h4>
    <table>
    <thead><tr><th style='text-align:left'>Description</th><th style='text-align:center'>Qty</th><th style='text-align:right'>Unit</th><th style='text-align:right'>Total</th></tr></thead>
    <tbody>
    {rows}
    </tbody>
    <tfoot>
    <tr class='total-row'><td></td><td></td><td style='text-align:right'>Subtotal</td><td style='text-align:right'>{data['currency']}{data['subtotal']:.2f}</td></tr>
    <tr class='total-row'><td></td><td></td><td style='text-align:right'>Total</td><td style='text-align:right'>{data['currency']}{data['total']:.2f}</td></tr>
    </tfoot>
    </table>
    """
    if data.get("notes"):
        html += f"<h4>Notes</h4><div>{escape(data['notes'])}</div>\n"
    html += f"<hr/><div style='font-size:0.9em;color:#555'>Generated from prompt: {escape(data.get('original_prompt',''))}</div>\n</body>\n</html>"
    return html
