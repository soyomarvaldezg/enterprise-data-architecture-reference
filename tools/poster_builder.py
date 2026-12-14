#!/usr/bin/env python3
"""Build the capability inventory poster from the spec below.

The poster is generated, not hand-edited: change the spec and run
`python3 -m tools.build --write`. `--check` fails when the committed SVG no
longer matches this module, so layout and colour changes are reviewable.

Geometry is computed: a column is as tall as its longest neighbour, so every
panel shares one height and the footnote baselines line up.
"""
import base64
import html
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORDMARK = REPO / "diagrams/wordmark.png"

BG = "#CFDDE6"
CARD = "#FFFFFF"
CARD_STROKE = "#657486"
INK = "#2D3141"
MUTED = "#4A5670"
ACCENT = "#08829C"
RULE = "#CFDDE6"
MONO = "Source Code Pro, monospace"
SANS = "DM Sans, sans-serif"

M = 40
GAP = 36
TOP = 104
HEADER_H = 52
CARD_H = 62
PITCH = 68
FIRST_GAP = 60
LABEL_GAP = 18
SECTION_GAP = 50
FOOTER_H = 60
SUBCOL_GAP = 12

# One hue per phase, the palette the yoruma maps use for this architecture,
# darkened so white header text clears WCAG AA for large type.
STAGE_COLORS = [
    dict(head="#657486", wash="#E7EAEE"),   # sources: gray
    dict(head="#1C7ED6", wash="#E3EEF8"),   # integration: blue
    dict(head="#087F5B", wash="#E2F0EA"),   # storage: green
    dict(head="#5C940D", wash="#EDF3DF"),   # serving: lime
    dict(head="#E8590C", wash="#F8EAE0"),   # consumption: orange
]
BAND_COLORS = [
    dict(head="#3B5BDB", wash="#E7ECFB"),   # governance & metadata: indigo
    dict(head="#343A40", wash="#E4E7EA"),   # platform & control: charcoal
]

# (width, header, stage name used by the guide, sections, footnote)
# A section is (label, cards[, columns]).
COLUMNS = [
    (450, "DATA SOURCES", "Data Sources", [
        ("INTERNAL SOURCES", [
            "Databases", "Applications", "Files & Documents",
            "Unstructured Data", "Messages & Events", "IoT Devices"]),
        ("EXTERNAL / CLOUD SOURCES", [
            "SaaS Applications", "External Databases", "External Files",
            "Streaming Data", "Third-Party Data"]),
    ], "Start with the sources you own or subscribe to."),
    (650, "INTEGRATION PLANE", "Integration Plane", [
        ("INGESTION PATTERNS", [
            "Batch", "Streaming", "Micro-batch",
            "CDC (Change Data Capture)", "Event-Driven", "Request/Response"]),
        ("INTEGRATION METHODS", [
            "Event Streaming", "Publish & Subscribe",
            "Database Connectivity (JDBC/ODBC)", "File Transfer (FTP/SFTP)"]),
        ("CONNECTIVITY", ["Private Service Connectivity"]),
    ], "Pick one pattern, one method, one connectivity path."),
    (650, "STORAGE & PROCESSING", "Enterprise Platform", [
        ("STORAGE · LOGICAL ZONES", [
            "Raw", "Standardized", "Curated", "Serving Views"]),
        ("PROCESSING · SERVICES", [
            "Data Transformation", "Batch Processing", "Stream Processing",
            "Event Processing", "Data Enrichment", "Entity Resolution",
            "Data Validation", "Schema Evolution"], 2),
        ("DATA PROVISIONING & SERVING", [
            "Published Datasets", "Materialized Views", "Data Marts"]),
    ], "Not every dataset crosses every zone."),
    (790, "SERVING & DATA PRODUCTS", "Serving & Data Products", [
        ("BUSINESS SEMANTICS", [
            "Business Definitions", "Business Metrics & KPIs",
            "Business Rules"]),
        ("CONTEXT & SEMANTIC SERVICES", [
            "Semantic Models", "Metric Models"]),
        ("ACCESS SERVICES", [
            "Data Products", "SQL Access", "REST & GraphQL APIs",
            "Federated Data Access", "Secure Data Sharing",
            "Activation & Reverse ETL"]),
    ], "Publish products, not raw tables."),
    (636, "DATA CONSUMPTION", "Data Consumption", [
        ("CONSUMERS & CHANNELS", [
            "Analysts", "Business Users", "Data Scientists", "ML Engineers",
            "Application Teams", "Partners"]),
        ("APPLICATIONS", ["Operational Applications", "Embedded Analytics"]),
        ("CONSUMPTION PATTERNS", [
            "Analytics & Reporting", "Self-Service Analytics",
            "Advanced Analytics & Data Science"]),
    ], "Start from the consumer, then trace backward."),
]

# (band label, [(card lines, chapter the box belongs to), ...])
BANDS = [
    ("GOVERNANCE & METADATA", [
        (("Enterprise Catalog",), "Metadata & Knowledge"),
        (("Data Lineage",), "Metadata & Knowledge"),
        (("Data Quality",), "Governance & Trust"),
        (("Data Privacy",), "Governance & Trust"),
        (("Identity & Authentication",), "Governance & Trust"),
        (("Policy as Code",), "Governance & Trust"),
        (("Lifecycle, Retention &", "Deletion"), "Governance & Trust"),
        (("Audit & Compliance", "Reporting"), "Governance & Trust"),
    ]),
    ("PLATFORM & CONTROL", [
        (("Data Contracts Enforcement",), "Control Plane"),
        (("Access Management",), "Control Plane"),
        (("Workflow & Orchestration",), "Control Plane"),
        (("CI/CD & DevOps",), "Platform Engineering"),
        (("Infrastructure as Code", "& GitOps"), "Platform Engineering"),
        (("Observability & Monitoring",), "Platform Engineering"),
        (("Security Engineering",), "Platform Engineering"),
        (("Cost Management &", "FinOps Governance"), "Platform Engineering"),
    ]),
]

BAND_H = 140
BAND_PITCH = 158
BAND_LABEL_W = 460
BAND_CARD_X = 528
BAND_CARD_W = 340.5
BAND_CARD_GAP = 12
BAND_CARD_Y = 28
BAND_CARD_H = 84

XS = [M]
for _w, _t, _s, _sec, _n in COLUMNS[:-1]:
    XS.append(XS[-1] + _w + GAP)
W = XS[-1] + COLUMNS[-1][0] + M

# The chapter each box belongs to, so the flows can link the right guide.
CARD_STAGE = {card: col[2] for col in COLUMNS
              for sec in col[3] for card in sec[1]}
CARD_PLANE = {" ".join(lines): group for _label, cards in BANDS
              for lines, group in cards}


def wordmark_uri():
    """The ValdezData wordmark, embedded so each SVG stands alone."""
    png = base64.b64encode(WORDMARK.read_bytes()).decode()
    return "data:image/png;base64," + png


def esc(s):
    return html.escape(s, quote=False)


def text(x, y, body, family, size, fill=INK, weight=400, anchor="middle",
         spacing=0):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" '
            f'letter-spacing="{spacing}">{esc(body)}</text>')


def rounded_header(x, y, w, h, r):
    return (f"M {x + r} {y} h {w - 2 * r} a {r} {r} 0 0 1 {r} {r} v {h - r} "
            f"h {-w} v {-(h - r)} a {r} {r} 0 0 1 {r} {-r} Z")


def section_height(section):
    cards = section[1]
    cols = section[2] if len(section) > 2 else 1
    rows = -(-len(cards) // cols)
    return LABEL_GAP + rows * CARD_H + (rows - 1) * (PITCH - CARD_H)


def column_height(sections):
    h = HEADER_H + FIRST_GAP
    for i, section in enumerate(sections):
        h += section_height(section)
        if i < len(sections) - 1:
            h += SECTION_GAP
    return h + FOOTER_H


ZONE_H = max(column_height(col[3]) for col in COLUMNS)
ZONE_BOTTOM = TOP + ZONE_H
BAND_TITLE_Y = ZONE_BOTTOM + 50
BAND_RULE_Y = ZONE_BOTTOM + 62
BAND_TOP = ZONE_BOTTOM + 70
H = BAND_TOP + len(BANDS) * BAND_PITCH - (BAND_PITCH - BAND_H) + M


def build_poster():
    out = []
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}">')
    add(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    add(text(M, 58, "DATA PLATFORM  ·  REFERENCE ARCHITECTURE",
             MONO, 36, weight=600, anchor="start", spacing=0.4))
    add(f'<rect x="{M}" y="80" width="{W - 2 * M}" height="3" rx="1.5" '
        f'fill="{ACCENT}"/>')

    for i, ((zw, title, _stage, sections, note), x) in enumerate(zip(COLUMNS, XS)):
        pal = STAGE_COLORS[i]
        add(f'<rect x="{x}" y="{TOP}" width="{zw}" height="{ZONE_H}" rx="12" '
            f'ry="12" fill="{pal["wash"]}" stroke="{RULE}" stroke-width="1.8"/>')
        add(f'<path d="{rounded_header(x, TOP, zw, HEADER_H, 12)}" '
            f'fill="{pal["head"]}"/>')
        add(text(x + zw / 2, TOP + 41, title, MONO, 30, fill="#FFFFFF",
                 weight=600, spacing=1.2))

        cx = x + 24
        cw = zw - 48
        blocks = [section_height(sec) for sec in sections]
        y = TOP + HEADER_H + FIRST_GAP
        for j, section in enumerate(sections):
            label, cards = section[0], section[1]
            cols = section[2] if len(section) > 2 else 1
            add(text(cx, y, label, MONO, 16.5, fill=MUTED, weight=600,
                     anchor="start", spacing=1.4))
            card_w = (cw - (cols - 1) * SUBCOL_GAP) / cols
            for k, card in enumerate(cards):
                col, row = k % cols, k // cols
                bx = cx + col * (card_w + SUBCOL_GAP)
                by = y + LABEL_GAP + row * PITCH
                add(f'<rect x="{bx}" y="{by}" width="{card_w}" height="{CARD_H}" '
                    f'rx="6" ry="6" fill="{CARD}" stroke="{CARD_STROKE}" '
                    f'stroke-width="1.3"/>')
                add(text(bx + card_w / 2, by + 38, card, SANS, 24, weight=600))
            y += blocks[j] + SECTION_GAP

        add(f'<rect x="{x + 16}" y="{ZONE_BOTTOM - 40}" width="{zw - 32}" '
            f'height="1.5" fill="{RULE}"/>')
        add(text(cx, ZONE_BOTTOM - 12, note, SANS, 16.5, fill=MUTED,
                 anchor="start", spacing=0.2))

    for k, (x0, zw) in enumerate(zip(XS[:-1], [c[0] for c in COLUMNS[:-1]])):
        cx = x0 + zw + GAP / 2
        cy = TOP + HEADER_H / 2
        add(f'<path d="M {cx - 10.5} {cy - 21} L {cx + 2.5} {cy} '
            f'L {cx - 10.5} {cy + 21} L {cx - 2.5} {cy + 21} L {cx + 10.5} {cy} '
            f'L {cx - 2.5} {cy - 21} Z" fill="{STAGE_COLORS[k + 1]["head"]}"/>')

    add(text(W / 2, BAND_TITLE_Y,
             "TWO CROSS-CUTTING BANDS   ·   APPLIED TO EVERY STAGE",
             MONO, 18, fill=MUTED, weight=600, spacing=1.2))
    add(f'<rect x="{M}" y="{BAND_RULE_Y}" width="{W - 2 * M}" height="1.5" '
        f'fill="{RULE}"/>')

    for i, (label, cards) in enumerate(BANDS):
        by = BAND_TOP + i * BAND_PITCH
        band = BAND_COLORS[i]
        add(f'<rect x="{M}" y="{by}" width="{W - 2 * M}" height="{BAND_H}" rx="10" '
            f'ry="10" fill="{band["wash"]}"/>')
        add(f'<rect x="{M}" y="{by}" width="{BAND_LABEL_W}" height="{BAND_H}" '
            f'rx="10" ry="10" fill="{band["head"]}"/>')
        add(text(M + BAND_LABEL_W / 2, by + BAND_H / 2 + 10, label, MONO, 28,
                 fill="#FFFFFF", weight=600, spacing=1.2))
        for j, (lines, _group) in enumerate(cards):
            cx = BAND_CARD_X + j * (BAND_CARD_W + BAND_CARD_GAP)
            cy = by + BAND_CARD_Y
            add(f'<rect x="{cx}" y="{cy}" width="{BAND_CARD_W}" '
                f'height="{BAND_CARD_H}" rx="6" ry="6" fill="{CARD}"/>')
            if len(lines) == 1:
                add(text(cx + BAND_CARD_W / 2, cy + 50, lines[0], SANS, 22,
                         weight=500))
            else:
                add(text(cx + BAND_CARD_W / 2, cy + 36, lines[0], SANS, 22,
                         weight=500))
                add(text(cx + BAND_CARD_W / 2, cy + 62, lines[1], SANS, 22,
                         weight=500))

    add(f'<image x="{W - M - 380}" y="20" width="380" height="46" '
        f'preserveAspectRatio="xMidYMid meet" href="{wordmark_uri()}"/>')
    add("</svg>")
    return "\n".join(out) + "\n"
