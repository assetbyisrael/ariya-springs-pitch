"""
Ariya Springs Pitch Generator – Land Republic
Run: python3 ariya_springs_app.py
Then open: http://localhost:5002

Requirements: pip install flask reportlab
"""

from flask import Flask, request, send_file, render_template_string
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import io

app = Flask(__name__)

# ── Brand Colors (Ariya Springs: forest green + burnt orange + cream) ──
FOREST    = colors.HexColor("#3D5A2E")
DARK_GREEN= colors.HexColor("#2A3D1E")
MID_GREEN = colors.HexColor("#5A7A40")
ORANGE    = colors.HexColor("#D4651A")
CREAM     = colors.HexColor("#FAF6EE")
WHITE     = colors.Color(1, 1, 1)
LIGHT_TAN = colors.HexColor("#F0E9D8")
DARK_ORANGE = colors.HexColor("#A8470E")

W, H = A4


# ── GOAL PARAGRAPHS ──────────────────────────────────────────────────────────
GOAL_PARAGRAPHS = {
    "invest": (
        "There is a particular kind of real estate investor who understands a simple truth that most people discover too late: "
        "the best deals are never announced loudly. They are buried in the quiet before infrastructure arrives, before the road "
        "gets paved with attention, before prices adjust to reality. Ido LGA was that quiet for a long time. It was the kind of "
        "place that Lagos investors drove past on the expressway without stopping, because they had already decided it was 'too far.' "
        "That perception was never based on data. It was based on habit. "
        "The Lagos-Ibadan Standard Gauge Railway changed that permanently when it commissioned the Omi-Adio/Ido Station in 2021, "
        "bringing Lagos commute time from this corridor to under two hours. Land prices around the station began adjusting within "
        "months of commissioning. Then the airport upgrade was announced, the state began formalizing land allocations in Ido and Egbeda, "
        "and the Oyo State government committed over N35 billion in real estate infrastructure investment across the wider metro over five years. "
        "Ariya Springs sits at the intersection of all of these triggers. The entry price of N1.5M for a 300 SQM plot with Certificate of "
        "Occupancy is not a developer's discount. It is a pre-appreciation price in a corridor that comparable markets, Mowe-Ofada after rail access, "
        "Epe after the Expressway, Ibeju-Lekki before Dangote, have shown can yield 250 to 500 percent appreciation within five years of "
        "trigger activation. Three of the five triggers at Ido are already active. The remaining two, the international airport opening and "
        "the Smart City programme, are already funded and calendared. "
        "The window is not hypothetical. It is measured in months, not years."
    ),
    "diaspora": (
        "If you live outside Nigeria and you are looking at home as an investment destination, you are dealing with a very specific kind of risk: "
        "you cannot walk the land, you cannot monitor the title process in person, and you cannot personally verify developer credibility from London, "
        "Houston, or Dubai. What you need is not a salesperson. You need a structured asset with institutional-grade documentation, a developer you can verify, "
        "and a growth story that does not depend on hype. "
        "Ariya Springs gives you all three. Land Republic Limited is CAC-registered in Nigeria (RC: 1866130), incorporated in Delaware, USA, "
        "LASRERA-licensed in Lagos State, REDAN-registered, and SCUML/EFCC compliant. That is not a list of marketing badges. "
        "That is a compliance stack that most Nigerian real estate developers do not have, and it exists specifically to protect buyers who cannot "
        "walk into the office and demand answers face to face. "
        "The title is Certificate of Occupancy, the gold-standard land title under Nigerian law, issued in your name with Deed of Assignment, "
        "Allocation Letter, and full survey. "
        "The investment thesis is simple: Ibadan is experiencing its largest infrastructure transformation since independence, land in Ido is still "
        "priced as though none of it has happened, and the corridor has a documented 3.49 percent annual population growth rate feeding structural "
        "housing demand. The asset you buy today in naira will not stay at today's naira price. It will grow. And because it is a physical asset "
        "in a naira economy, it hedges you against the exact depreciation pressure you worry about from abroad."
    ),
    "portfolio": (
        "A resilient investment portfolio, especially one built in a naira economy, needs assets that do three things simultaneously: "
        "protect against inflation, appreciate in nominal value, and hold physical, transferable worth. Ariya Springs delivers all three. "
        "Land is the one Nigerian asset class that has never permanently declined in naira terms. "
        "But not all land is equal. The difference between land that sits still and land that multiplies is infrastructure convergence. "
        "Ido LGA currently sits at the intersection of four documented infrastructure triggers: the operational Lagos-Ibadan Railway at Omi-Adio Station, "
        "the Samuel Ladoke Akintola Airport upgrade from 100,000 to 1,000,000 passenger capacity, the Oyo State formal land allocation push in the Ido-Egbeda corridor, "
        "and the Ibadan Smart City and Urban Renewal Programme with French investment (MEDEF, Paris) confirmed. "
        "Comparable corridors: Mowe-Ofada in Ogun after rail and road access reached 200 to 350 percent appreciation over five years. "
        "Ibeju-Lekki after the Dangote Refinery and new airport announcement reached 500 to 800 percent. Epe after the Expressway reached 400 to 600 percent. "
        "Ido's target internal rate of return is 34 percent on a five-year hold, modeled conservatively against those comps. "
        "At N1.5M entry with C of O title and no leverage required, the capital efficiency here is exceptional."
    ),
    "firstland": (
        "Owning land in Nigeria is one of the most psychologically loaded financial decisions a young professional can make, "
        "because the Nigerian property market has historically been full of stories that end badly: omonile disputes, family land complications, "
        "documents that do not hold up in court, developers that disappear. "
        "Ariya Springs is designed for the buyer who wants their first land purchase to be the last time they have to worry about documentation. "
        "You receive a Certificate of Occupancy in your name, a Deed of Assignment, an Allocation Letter, a Provisional Survey, and a Contract of Sale. "
        "Land Republic is REDAN-registered, LASRERA-licensed in Lagos, and SCUML/EFCC compliant. The title is C of O, the most legally enforceable "
        "title under the Land Use Act. "
        "The entry point starts at N1.5 million for 300 SQM, with a 6-month interest-free payment plan requiring only N1M to start. "
        "Ibadan is Nigeria's third-largest city with 4.1 million residents, and Ido LGA is its fastest-growing corridor, sitting 22km from Samuel Ladoke "
        "Akintola Airport and 28km from Ibadan city centre. The land you buy now in a pre-appreciation corridor is the foundation of every other asset "
        "you will ever build. Start with a clean title. Start with infrastructure behind you."
    ),
    "rental": (
        "Residential land in a growing corridor does not need to remain idle while it appreciates. "
        "Ido LGA has the Polytechnic, Ibadan's campus sitting in proximity to the estate, generating consistent rental demand from academic staff "
        "and students that runs independent of the broader property cycle. The Lagos-Ibadan Railway at Omi-Adio Station has created a new class of "
        "commuter resident: Lagos-employed professionals who want to live in Ibadan's lower-cost environment and commute by rail. "
        "Both pools represent rental demand that existed before Ariya Springs was planned. "
        "For the investor who builds on their plot, Ido offers one of the few suburban Ibadan corridors where build-to-let makes sense right now: "
        "low land acquisition cost, rising residential demand driven by urban migration and infrastructure upgrades, and a population growing at 3.49 percent "
        "annually in a city where the housing deficit is structurally embedded. "
        "The 300 SQM Starter plot at N1.5M and the 500 SQM Standard plot at N2.5M are both sized to accommodate single residential units "
        "that can generate rental income within 18 to 24 months of build completion."
    ),
}

GOAL_LABELS = {
    "invest":    "Grow Capital Through Land Investment",
    "diaspora":  "Invest Securely from Abroad",
    "portfolio": "Diversify and Strengthen My Portfolio",
    "firstland": "Buy My First Plot of Land",
    "rental":    "Develop a Rental Income Asset",
}

PROFILE_TAGS = {
    "nigeria":  "Nigeria-Based Investor",
    "diaspora": "Diaspora Investor",
}

# ── HTML FORM & PREVIEW ───────────────────────────────────────────────────────
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Ariya Springs Pitch Generator | Land Republic</title>
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Segoe UI', Arial, sans-serif; background: #2A3D1E; color: #FAF6EE; min-height: 100vh; }

  /* HERO */
  .hero { background: linear-gradient(135deg, #2A3D1E 0%, #3D5A2E 55%, #2A3D1E 100%); padding: 48px 32px 36px; text-align: center; border-bottom: 3px solid #D4651A; }
  .hero-badge { display: inline-block; background: #D4651A; color: #FAF6EE; font-size: 11px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; padding: 6px 18px; border-radius: 2px; margin-bottom: 18px; }
  .hero h1 { font-family: Georgia, serif; font-size: 2.6rem; font-weight: 700; color: #FAF6EE; line-height: 1.15; margin-bottom: 10px; }
  .hero h1 span { color: #D4651A; }
  .hero p { font-size: 1rem; color: #B8CCA0; max-width: 560px; margin: 0 auto; line-height: 1.6; }

  /* STATS */
  .stats-bar { display: flex; justify-content: center; background: #D4651A; }
  .stat { flex: 1; text-align: center; padding: 14px 10px; border-right: 1px solid rgba(42,61,30,0.25); color: #2A3D1E; }
  .stat:last-child { border-right: none; }
  .stat-num { font-size: 1.4rem; font-weight: 800; display: block; }
  .stat-label { font-size: 0.7rem; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; opacity: 0.8; }

  /* FORM */
  .form-wrap { max-width: 720px; margin: 40px auto; background: #3D5A2E; border-radius: 8px; padding: 40px 44px; box-shadow: 0 8px 40px rgba(0,0,0,0.5); border: 1px solid rgba(212,101,26,0.3); }
  .form-wrap h2 { font-family: Georgia, serif; font-size: 1.5rem; color: #D4651A; margin-bottom: 8px; }
  .form-wrap > p { color: #B8CCA0; font-size: 0.9rem; margin-bottom: 28px; line-height: 1.5; }
  .field-group { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
  .field-group.single { grid-template-columns: 1fr; }
  .field { display: flex; flex-direction: column; margin-bottom: 18px; }
  .field label { font-size: 0.78rem; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; color: #B8CCA0; margin-bottom: 7px; }
  .field input, .field select { background: #2A3D1E; border: 1px solid rgba(212,101,26,0.35); border-radius: 4px; color: #FAF6EE; font-size: 0.95rem; padding: 11px 14px; outline: none; transition: border 0.2s; }
  .field input:focus, .field select:focus { border-color: #D4651A; }
  .field select option { background: #2A3D1E; }
  .divider { border: none; border-top: 1px solid rgba(212,101,26,0.18); margin: 28px 0 20px; }
  .section-label { font-size: 0.7rem; letter-spacing: 2px; text-transform: uppercase; color: #D4651A; font-weight: 700; margin-bottom: 16px; }

  /* BUTTONS */
  .btn-row { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 28px; }
  .submit-btn { flex: 1; background: #D4651A; color: #FAF6EE; font-size: 0.95rem; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; padding: 16px; border: none; border-radius: 4px; cursor: pointer; transition: background 0.2s; }
  .submit-btn:hover { background: #A8470E; }
  .submit-btn.secondary { background: #5A7A40; color: #FAF6EE; }
  .submit-btn.secondary:hover { background: #3D5A2E; border: 1px solid #D4651A; }

  /* PREVIEW CARD */
  .preview-wrap { max-width: 820px; margin: 0 auto 60px; padding: 0 16px; }
  .preview-heading { font-family: Georgia, serif; font-size: 1.25rem; color: #D4651A; margin: 32px 0 16px; text-align: center; }
  .pv-card { background: #fff; border-radius: 8px; overflow: hidden; border: 1px solid #ccc; }
  .pv-hero { background: #2A3D1E; padding: 44px 40px 36px; border-bottom: 3px solid #D4651A; }
  .pv-badge { display: inline-block; background: #D4651A; color: #FAF6EE; font-size: 9px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; padding: 5px 14px; border-radius: 2px; margin-bottom: 16px; }
  .pv-hero h2 { font-family: Georgia, serif; font-size: clamp(20px, 3vw, 28px); color: #fff; line-height: 1.25; margin-bottom: 10px; }
  .pv-hero p { font-size: 12px; color: #B8CCA0; line-height: 1.7; max-width: 480px; }
  .pv-stats { display: flex; background: #D4651A; }
  .pv-stat { flex: 1; text-align: center; padding: 12px 8px; border-right: 1px solid rgba(42,61,30,0.22); }
  .pv-stat:last-child { border-right: none; }
  .pv-stat-n { display: block; font-size: 16px; font-weight: 800; color: #2A3D1E; }
  .pv-stat-l { display: block; font-size: 7px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; color: rgba(42,61,30,0.7); margin-top: 2px; }
  .pv-sec { padding: 28px 40px; border-bottom: 1px solid #e8e8e8; background: #fff; }
  .pv-sec.cream { background: #FAF6EE; }
  .pv-sec.dark { background: #2A3D1E; }
  .pv-sec.orange-bg { background: #D4651A; }
  .pv-slbl { font-size: 8px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; color: #D4651A; display: block; margin-bottom: 10px; }
  .pv-sec.dark .pv-slbl { color: #F0A060; }
  .pv-sec.orange-bg .pv-slbl { color: rgba(42,61,30,0.65); }
  .pv-sec h3 { font-family: Georgia, serif; font-size: 18px; color: #2A3D1E; margin-bottom: 12px; line-height: 1.3; }
  .pv-sec.dark h3 { color: #fff; }
  .pv-sec.orange-bg h3 { color: #2A3D1E; font-size: 22px; }
  .pv-sec p { font-size: 13px; color: #333; line-height: 1.8; }
  .pv-sec.dark p { color: rgba(255,255,255,0.72); }
  .pv-sec.orange-bg p { color: rgba(42,61,30,0.78); }

  /* IDO CONTEXT RIBBON */
  .ido-timeline { display: flex; flex-direction: column; gap: 0; margin-top: 14px; }
  .ido-event { display: flex; gap: 14px; align-items: flex-start; padding: 12px 0; border-bottom: 1px solid #e0ddd4; }
  .ido-event:last-child { border-bottom: none; }
  .ido-year { font-family: Georgia, serif; font-size: 16px; font-weight: 700; color: #D4651A; min-width: 52px; }
  .ido-desc { font-size: 12px; color: #333; line-height: 1.6; }
  .ido-desc strong { color: #2A3D1E; display: block; font-size: 13px; margin-bottom: 2px; }

  /* PRICE COMPARISON TABLE */
  .loc-tbl { width: 100%; border-collapse: collapse; margin-top: 14px; }
  .loc-tbl td { padding: 9px 12px; font-size: 12px; border-bottom: 1px solid #e0e8d8; vertical-align: middle; }
  .loc-tbl td:first-child { font-weight: 700; color: #3D5A2E; background: #EDF4E0; width: 38%; }
  .loc-tbl td:last-child { color: #222; }
  .loc-tbl tr:nth-child(even) td:last-child { background: #FAF6EE; }

  /* PLOT SIZE TABLE */
  .size-tbl { width: 100%; border-collapse: collapse; margin-top: 14px; }
  .size-tbl th { padding: 10px 8px; text-align: center; font-size: 11px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; }
  .size-tbl th.starter { background: #3D5A2E; color: #FAF6EE; }
  .size-tbl th.standard { background: #D4651A; color: #FAF6EE; }
  .size-tbl td { padding: 10px 8px; text-align: center; font-size: 12px; border: 1px solid #dde8d0; }
  .size-tbl .sz-dim { font-size: 16px; font-weight: 700; line-height: 1.3; }
  .size-tbl .sz-dim.starter { color: #3D5A2E; background: #EDF4E0; }
  .size-tbl .sz-dim.standard { color: #A8470E; background: #FDE8D8; }
  .size-tbl .sz-use { color: #444; background: #FAF6EE; font-size: 11px; line-height: 1.6; }
  .size-tbl .sz-price { font-size: 14px; font-weight: 700; }
  .size-tbl .sz-price.starter { color: #3D5A2E; background: #EDF4E0; }
  .size-tbl .sz-price.standard { color: #A8470E; background: #FDE8D8; }

  /* PRICING TABLE */
  .price-tbl { width: 100%; border-collapse: collapse; margin-top: 14px; }
  .price-tbl th { background: #2A3D1E; color: #D4651A; font-size: 8.5px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; padding: 10px 8px; text-align: center; }
  .price-tbl td { padding: 10px 8px; text-align: center; font-size: 12px; border-bottom: 1px solid rgba(61,90,46,0.3); }
  .price-tbl tr:nth-child(odd) td { background: #3D5A2E; color: #FAF6EE; }
  .price-tbl tr:nth-child(even) td { background: #5A7A40; color: #FAF6EE; }
  .price-tbl td.cat { font-weight: 700; color: #fff; }
  .price-tbl td.amt { font-weight: 700; color: #F0C07A; font-size: 14px; }

  /* PAYMENT NOTE */
  .pay-note { margin-top: 12px; background: #1E2E14; border: 1px solid #3D5A2E; border-radius: 4px; }
  .pay-note-row { display: flex; border-bottom: 1px solid rgba(212,101,26,0.2); }
  .pay-note-row:last-child { border-bottom: none; }
  .pay-cell { flex: 1; padding: 10px 14px; border-right: 1px solid rgba(90,122,64,0.4); }
  .pay-cell:last-child { border-right: none; }
  .pay-lbl { font-size: 8px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: #D4651A; display: block; margin-bottom: 4px; }
  .pay-val { font-size: 12px; color: #FAF6EE; line-height: 1.5; }

  /* WHY IT WORKS */
  .why-items { margin-top: 14px; }
  .why-item { display: flex; gap: 14px; margin-bottom: 10px; background: #FAF6EE; border-bottom: 1px solid #dde8d0; padding: 14px; }
  .why-num { font-family: Georgia, serif; font-size: 28px; font-weight: 700; color: #D4651A; min-width: 40px; line-height: 1; }
  .why-content h4 { font-size: 13px; font-weight: 700; color: #2A3D1E; margin-bottom: 6px; }
  .why-content p { font-size: 12px; color: #444; line-height: 1.6; }

  /* RISK TABLE */
  .risk-tbl { width: 100%; border-collapse: collapse; margin-top: 14px; }
  .risk-tbl th { background: #2A3D1E; color: #D4651A; font-size: 8.5px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; padding: 9px 10px; text-align: left; }
  .risk-tbl td { padding: 9px 10px; font-size: 12px; border-bottom: 1px solid #dde8d0; color: #333; }
  .risk-tbl td:first-child { font-weight: 700; color: #2A3D1E; }
  .risk-badge { display: inline-block; font-size: 9px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; padding: 2px 8px; border-radius: 2px; }
  .risk-badge.low { background: #D4651A; color: #fff; }
  .risk-badge.med { background: #3D5A2E; color: #FAF6EE; }
  .risk-badge.vlow { background: #5A7A40; color: #fff; }

  /* CORRIDOR COMPARISON */
  .comp-tbl { width: 100%; border-collapse: collapse; margin-top: 14px; }
  .comp-tbl th { background: #2A3D1E; color: #D4651A; font-size: 8.5px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; padding: 9px 10px; text-align: left; }
  .comp-tbl td { padding: 9px 10px; font-size: 12px; border-bottom: 1px solid #dde8d0; color: #333; }
  .comp-tbl td:first-child { font-weight: 700; color: #2A3D1E; }
  .comp-tbl td.ido { color: #3D5A2E; font-weight: 600; background: #EDF4E0; }
  .comp-tbl tr:nth-child(even) td { background: #FAF6EE; }
  .comp-tbl tr:nth-child(even) td.ido { background: #EDF4E0; }

  /* CTA */
  .cta-block { background: #3D5A2E; border-top: 3px solid #D4651A; padding: 32px 40px; }
  .cta-block .pv-slbl { color: #F0A060; }
  .cta-block h3 { font-family: Georgia, serif; font-size: 22px; color: #D4651A; margin-bottom: 10px; line-height: 1.3; }
  .cta-block p { font-size: 13px; color: rgba(255,255,255,0.78); line-height: 1.8; margin-bottom: 18px; }
  .cta-contacts { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 16px; }
  .cta-ci { background: #2A3D1E; border-radius: 3px; padding: 10px 16px; }
  .cta-ci-l { font-size: 8px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: #D4651A; display: block; margin-bottom: 3px; }
  .cta-ci-v { font-size: 12px; color: #fff; font-weight: 500; }
  .cta-sig { font-size: 11px; color: rgba(255,255,255,0.45); margin-top: 10px; }

  .footer { text-align: center; padding: 28px; color: #5A7A40; font-size: 0.8rem; }

  @media (max-width: 580px) {
    .field-group { grid-template-columns: 1fr; }
    .form-wrap { padding: 28px 18px; }
    .hero h1 { font-size: 1.8rem; }
    .stats-bar, .pv-stats { flex-wrap: wrap; }
    .stat, .pv-stat { min-width: 50%; }
    .pv-sec, .pv-hero, .cta-block { padding: 22px 18px; }
    .btn-row { flex-direction: column; }
  }
</style>
</head>
<body>

<div class="hero">
  <span class="hero-badge">A Development by Land Republic</span>
  <h1>Ariya Springs<br><span>Pitch Generator</span></h1>
  <p>Ido, Ibadan, Oyo State. Generate a personalized, PDF-ready investor pitch in seconds.</p>
</div>

<div class="stats-bar">
  <div class="stat"><span class="stat-num">N1.5M</span><span class="stat-label">Entry Price (300 SQM)</span></div>
  <div class="stat"><span class="stat-num">34%</span><span class="stat-label">Target IRR (5-Year)</span></div>
  <div class="stat"><span class="stat-num">C of O</span><span class="stat-label">Title Security</span></div>
  <div class="stat"><span class="stat-num">3.49%</span><span class="stat-label">Ibadan Annual Growth</span></div>
</div>

<div class="form-wrap">
  <h2>Generate a Pitch</h2>
  <p>Fill in your prospect's details and investment goal. The generator produces a tailored pitch document with the Ido corridor story, live data, and your consultant signature.</p>
  <form method="POST" action="/generate">
    <div class="section-label">Prospect Details</div>
    <div class="field-group">
      <div class="field">
        <label>Title</label>
        <select name="title">
          <option value="Mr.">Mr.</option>
          <option value="Mrs.">Mrs.</option>
          <option value="Ms.">Ms.</option>
          <option value="Dr.">Dr.</option>
          <option value="Engr.">Engr.</option>
          <option value="Barr.">Barr.</option>
          <option value="Prof.">Prof.</option>
          <option value="Chief">Chief</option>
          <option value="Alhaji">Alhaji</option>
          <option value="Alhaja">Alhaja</option>
        </select>
      </div>
      <div class="field">
        <label>First Name</label>
        <input type="text" name="first_name" placeholder="e.g. Adebayo" required>
      </div>
    </div>
    <div class="field-group">
      <div class="field">
        <label>Occupation / Role</label>
        <input type="text" name="occupation" placeholder="e.g. Civil Engineer, Business Owner">
      </div>
      <div class="field">
        <label>Investor Profile</label>
        <select name="profile">
          <option value="nigeria">Nigeria-Based Investor</option>
          <option value="diaspora">Diaspora Investor</option>
        </select>
      </div>
    </div>
    <hr class="divider">
    <div class="section-label">Investment Goal</div>
    <div class="field-group single">
      <div class="field">
        <label>Primary Goal</label>
        <select name="goal">
          <option value="invest">Grow Capital Through Land Investment</option>
          <option value="diaspora">Invest Securely from Abroad</option>
          <option value="portfolio">Diversify and Strengthen My Portfolio</option>
          <option value="firstland">Buy My First Plot of Land</option>
          <option value="rental">Develop a Rental Income Asset</option>
        </select>
      </div>
    </div>
    <div class="field-group">
      <div class="field">
        <label>Plot Size Interest</label>
        <select name="plotsize">
          <option value="all">Show Both Sizes</option>
          <option value="starter">Starter Only (300 SQM – N1.5M)</option>
          <option value="standard">Standard Only (500 SQM – N2.5M)</option>
        </select>
      </div>
    </div>
    <hr class="divider">
    <div class="section-label">Consultant Details</div>
    <div class="field-group">
      <div class="field">
        <label>Your Name</label>
        <input type="text" name="agent_name" placeholder="Israel Toluwalope OLALEYE" value="Israel Toluwalope OLALEYE">
      </div>
      <div class="field">
        <label>Your Phone</label>
        <input type="text" name="agent_phone" placeholder="+2349033499271" value="+2349033499271">
      </div>
    </div>
    <div class="field-group">
      <div class="field">
        <label>Your Email (optional)</label>
        <input type="text" name="agent_email" placeholder="your@email.com">
      </div>
      <div class="field">
        <label>Social Handle (optional)</label>
        <input type="text" name="agent_social" placeholder="@asset_by_israel">
      </div>
    </div>
    <div class="field-group single">
      <div class="field">
        <label>Your Tagline (optional)</label>
        <input type="text" name="agent_tagline" placeholder="Your Favorite Real Estate Consultant">
      </div>
    </div>
    <div class="field-group single">
      <div class="field">
        <label>Property URL (optional)</label>
        <input type="text" name="property_url" placeholder="www.landrepublic.co/properties/ariya-springs" value="www.landrepublic.co/properties/ariya-springs">
      </div>
    </div>
    <div class="btn-row">
      <button type="submit" name="action" value="preview" class="submit-btn secondary">Preview Pitch</button>
      <button type="submit" name="action" value="pdf" class="submit-btn">Download PDF</button>
    </div>
  </form>
</div>

{% if preview %}
<div class="preview-wrap">
  <p class="preview-heading">Pitch Preview for {{ full_title }}</p>
  <div class="pv-card">

    <!-- HERO -->
    <div class="pv-hero">
      <span class="pv-badge">Land Republic | Ariya Springs | Ido, Ibadan</span>
      <h2>{{ full_title }},<br>Ibadan's Next Frontier Is Already Funded.</h2>
      <p>{{ hero_sub }}</p>
    </div>

    <!-- STATS BAR -->
    <div class="pv-stats">
      <div class="pv-stat"><span class="pv-stat-n">N1.5M</span><span class="pv-stat-l">Entry (300 SQM)</span></div>
      <div class="pv-stat"><span class="pv-stat-n">34%</span><span class="pv-stat-l">Target IRR 5yr</span></div>
      <div class="pv-stat"><span class="pv-stat-n">C of O</span><span class="pv-stat-l">Title Security</span></div>
      <div class="pv-stat"><span class="pv-stat-n">3.49%</span><span class="pv-stat-l">Ibadan Growth p.a.</span></div>
      <div class="pv-stat"><span class="pv-stat-n">28M+</span><span class="pv-stat-l">Nigeria Housing Deficit</span></div>
    </div>

    <!-- INVESTMENT BRIEF -->
    <div class="pv-sec cream">
      <span class="pv-slbl">{{ full_title }}, Here Is Why This Is the Right Moment</span>
      <h3>The Case for Ariya Springs</h3>
      <p>{{ goal_para }}</p>
    </div>

    <!-- IDO CORRIDOR STORY -->
    <div class="pv-sec">
      <span class="pv-slbl">{{ full_title }}, Here Is What Changed in Ido</span>
      <h3>Ido Was Not Overlooked. It Was Early.</h3>
      <p>For most of the 2000s and early 2010s, Ido was the kind of location that experienced real estate investors
      filed under "noted, not now." Land sold for well under N500,000 per plot. The perception was distance.
      The reality was timing. What kept Ido at low prices was not a lack of fundamentals, it was a lack of
      infrastructure to unlock them. That infrastructure has now arrived in layers, and each layer has moved land prices upward.</p>
      <div class="ido-timeline">
        <div class="ido-event">
          <span class="ido-year">2019</span>
          <div class="ido-desc"><strong>The Quiet Before</strong>Plots in Ido were selling at N300,000 to N600,000 for structured estates. The corridor was active with farming and scattered residential but no formal estate ecosystem.</div>
        </div>
        <div class="ido-event">
          <span class="ido-year">2021</span>
          <div class="ido-desc"><strong>The Railway Activates</strong>President Buhari commissioned the Lagos-Ibadan Standard Gauge Railway on June 10, 2021. The line stops at Samuel Ladoke Akintola Station in Omi-Adio, 8km from the Ariya Springs site. Lagos-Ibadan commute time dropped to under two hours. Prices around the station corridor began moving within months.</div>
        </div>
        <div class="ido-event">
          <span class="ido-year">2023</span>
          <div class="ido-desc"><strong>Developer Attention Arrives</strong>Formal estates begin launching in the Ido-Omi-Adio corridor as developers respond to railway-led price signals. Entry prices for C of O plots begin moving from below N1M toward N1.5M range. Ibadan-wide land prices in comparable peri-urban zones double within 3 years per NaijaEstate field surveys.</div>
        </div>
        <div class="ido-event">
          <span class="ido-year">2025</span>
          <div class="ido-desc"><strong>State Formalises Ido Land</strong>Oyo State records notable uptick in documented land allocations in Ido and Egbeda corridors. Government emphasis on transparent title and formal allocation reduces omonile risk. Ariya Springs launches with C of O title secured before sale.</div>
        </div>
        <div class="ido-event">
          <span class="ido-year">2026</span>
          <div class="ido-desc"><strong>Airport Upgrade Targets International Status</strong>Samuel Ladoke Akintola Airport international terminal targets June 2026 opening. Runway extended from 2,400m to 3,000m. Passenger capacity scaling from 100,000 to 1,000,000 annually. First Hajj flight from Ibadan in 2026. Airport is 22km from site.</div>
        </div>
      </div>
    </div>

    <!-- LOCATION FACTS -->
    <div class="pv-sec cream">
      <span class="pv-slbl">{{ full_title }}, Here Is the Location Picture</span>
      <h3>Ido, Ibadan: What the Data Shows</h3>
      <table class="loc-tbl">
        <tr><td>Full Address</td><td>Ido LGA, along the Omi-Adio–Ido corridor, Ibadan, Oyo State</td></tr>
        <tr><td>Distance to Airport</td><td>Approx. 22km from Samuel Ladoke Akintola Airport (upgrading to international)</td></tr>
        <tr><td>Distance to City Centre</td><td>28km from Ibadan central business district</td></tr>
        <tr><td>Railway Access</td><td>8km to Omi-Adio Station (Lagos-Ibadan Standard Gauge – operational since 2021)</td></tr>
        <tr><td>Road Access</td><td>Omi-Adio Road, Lagos-Ibadan Expressway, Akala Expressway</td></tr>
        <tr><td>Nearby Institutions</td><td>The Polytechnic, Ibadan Ido Campus (rental demand driver)</td></tr>
        <tr><td>LGA Land Area</td><td>1,017 km² – largest underdeveloped peri-urban LGA in Ibadan metro</td></tr>
        <tr><td>Land Suited for Development</td><td>65%+ (derived savanna soil, excellent for construction)</td></tr>
        <tr><td>Ibadan Population (2025 est.)</td><td>4.14 million (3.49% annual growth, UN World Urbanisation Prospects)</td></tr>
        <tr><td>Oyo State RE Investment (5yr)</td><td>N35 billion documented</td></tr>
      </table>
    </div>

    <!-- PLOT SIZES -->
    <div class="pv-sec">
      <span class="pv-slbl">{{ full_title }}, Here Is What Each Plot Looks Like</span>
      <h3>Plot Options at Ariya Springs</h3>
      <table class="size-tbl">
        <thead>
          <tr>
            {% if show_starter %}<th class="starter">Starter Plot</th>{% endif %}
            {% if show_standard %}<th class="standard">Standard Plot</th>{% endif %}
          </tr>
        </thead>
        <tbody>
          <tr>
            {% if show_starter %}<td class="sz-dim starter">300 SQM<br><small>32ft × 100ft</small></td>{% endif %}
            {% if show_standard %}<td class="sz-dim standard">500 SQM<br><small>50ft × 100ft</small></td>{% endif %}
          </tr>
          <tr>
            {% if show_starter %}<td class="sz-use">Residential build, short-let unit, duplex, buy and hold</td>{% endif %}
            {% if show_standard %}<td class="sz-use">Larger residential build, compound home, or estate sub-division</td>{% endif %}
          </tr>
          <tr>
            {% if show_starter %}<td class="sz-price starter">N1,500,000</td>{% endif %}
            {% if show_standard %}<td class="sz-price standard">N2,500,000</td>{% endif %}
          </tr>
        </tbody>
      </table>
      <div class="pay-note">
        <div class="pay-note-row">
          <div class="pay-cell"><span class="pay-lbl">Payment Plans</span><span class="pay-val">Outright or 6-month interest-free (N1M initial deposit)</span></div>
          <div class="pay-cell"><span class="pay-lbl">Title</span><span class="pay-val">Certificate of Occupancy (C of O)</span></div>
        </div>
        <div class="pay-note-row">
          <div class="pay-cell"><span class="pay-lbl">Documents Included</span><span class="pay-val">Provisional Survey &middot; Deed of Assignment &middot; Allocation Letter &middot; Contract of Sale &middot; Payment Receipt</span></div>
        </div>
        <div class="pay-note-row">
          <div class="pay-cell" style="flex:3;"><span class="pay-lbl">Payment Account</span><span class="pay-val">Land Republic Limited &nbsp;&middot;&nbsp; 78 Finance Company or 78 MFB &nbsp;&middot;&nbsp; Account No: 0001549819</span></div>
        </div>
      </div>
    </div>

    <!-- WHY IT WORKS -->
    <div class="pv-sec cream">
      <span class="pv-slbl">{{ full_title }}, Here Is the Investment Logic at a Glance</span>
      <h3>Five Reasons the Ariya Springs Thesis Holds</h3>
      <div class="why-items">
        <div class="why-item"><div class="why-num">01</div><div class="why-content"><h4>Multiple Infrastructure Triggers, Not a Single-Event Bet</h4><p>Railway (operational), Airport upgrade (in progress), Omi-Adio Road corridor, Formal land allocation push, Smart City programme. Five independent triggers are compressing at the same time in one corridor.</p></div></div>
        <div class="why-item"><div class="why-num">02</div><div class="why-content"><h4>C of O Title on Entry, Not as a Promise</h4><p>Certificate of Occupancy is issued before sale. You are not waiting for a title to come through. You are buying a fully documented asset from day one.</p></div></div>
        <div class="why-item"><div class="why-num">03</div><div class="why-content"><h4>The Lowest Entry Price Among Major Comparable Corridors</h4><p>N1.5M for 300 SQM in Ido vs N40M+ in Bodija, N80M+ in Gwarinpa, N200M+ in Lekki. Ido offers the largest documented discount to a Nigerian metro with clear title. That gap is closing.</p></div></div>
        <div class="why-item"><div class="why-num">04</div><div class="why-content"><h4>Structural Housing Demand, Not Speculative</h4><p>Nigeria's housing deficit exceeds 28 million units. 700,000 new homes are needed annually. Ibadan is growing at 3.49% per year. Formal residential estates with C of O in Ido are genuinely scarce relative to documented demand.</p></div></div>
        <div class="why-item"><div class="why-num">05</div><div class="why-content"><h4>Developer Track Record and Full Compliance</h4><p>Land Republic is CAC-registered (RC: 1866130), Delaware-incorporated, LASRERA-licensed, REDAN-registered, and SCUML/EFCC compliant. This is not a startup developer operating on trust. It is a documented compliance stack.</p></div></div>
      </div>
    </div>

    <!-- CORRIDOR COMPARISON -->
    <div class="pv-sec dark">
      <span class="pv-slbl">{{ full_title }}, Here Is How Comparable Corridors Have Performed</span>
      <h3>What Happens When Infrastructure Arrives</h3>
      <table class="comp-tbl" style="margin-top:14px;">
        <thead><tr><th>Corridor</th><th>Trigger Event</th><th>5-Year Appreciation</th></tr></thead>
        <tbody>
          <tr><td>Epe, Lagos</td><td>Lekki-Epe Expressway</td><td>400 – 600%</td></tr>
          <tr><td>Ibeju-Lekki</td><td>Dangote Refinery + Airport</td><td>500 – 800%</td></tr>
          <tr><td>Mowe-Ofada, Ogun</td><td>Lagos Rail + Road Access</td><td>200 – 350%</td></tr>
          <tr><td class="ido">Ido, Ibadan</td><td class="ido">Railway + Airport (projected)</td><td class="ido">250 – 500% (est.)</td></tr>
        </tbody>
      </table>
      <p style="margin-top:14px; font-size:11px; color:rgba(255,255,255,0.45);">Source: Land Republic product paper. Indicative projections based on comparable peri-urban corridor performance, adjusted for Ibadan lower base and documented infrastructure spend. Not guaranteed returns.</p>
    </div>

    <!-- RISK TABLE -->
    <div class="pv-sec cream">
      <span class="pv-slbl">{{ full_title }}, Here Are the Risks and the Mitigants</span>
      <h3>An Honest Risk Assessment</h3>
      <table class="risk-tbl">
        <thead><tr><th>Risk Factor</th><th>Level</th><th>Mitigant</th></tr></thead>
        <tbody>
          <tr><td>Naira Depreciation</td><td><span class="risk-badge med">Medium</span></td><td>Naira asset in naira economy. Nominal land appreciation in infrastructure corridors historically outpaces FX movement.</td></tr>
          <tr><td>Liquidity</td><td><span class="risk-badge med">Medium</span></td><td>Resale window 3-12 months. This is a 3-7 year hold. Do not enter if you need capital within 12 months.</td></tr>
          <tr><td>Infrastructure Delay</td><td><span class="risk-badge med">Medium</span></td><td>Railway is already active. Airport upgrade is federal-funded. Appreciation thesis has five independent triggers, not one.</td></tr>
          <tr><td>Policy / Government</td><td><span class="risk-badge low">Low</span></td><td>C of O survives gubernatorial transitions. Railway and airport are federal infrastructure. Land Republic holds full compliance stack.</td></tr>
          <tr><td>Oversupply</td><td><span class="risk-badge low">Low</span></td><td>Formal C of O estates in Ido remain genuinely scarce. 28M-unit national deficit is structural. Supply cannot outrun demand here in a 3-7 year window.</td></tr>
          <tr><td>Title / Documentation</td><td><span class="risk-badge vlow">Very Low</span></td><td>C of O issued before sale. Full documentation package at purchase. REDAN-registered, SCUML-compliant developer. No documentation gaps.</td></tr>
        </tbody>
      </table>
    </div>

    <!-- CTA -->
    <div class="cta-block">
      <span class="pv-slbl">{{ full_title }}, Here Is the Next Step</span>
      <h3>The Window Is Open. The Infrastructure Is Already Moving.</h3>
      <p>Ariya means celebration. The best celebrations are planned in advance. Entry pricing at this level in a documented infrastructure corridor will not hold indefinitely. Allocation is limited. Reach out directly to reserve your plot or schedule a site inspection.</p>
      <div class="cta-contacts">
        <div class="cta-ci"><span class="cta-ci-l">Consultant</span><span class="cta-ci-v">{{ agent_name }}</span></div>
        <div class="cta-ci"><span class="cta-ci-l">Phone</span><span class="cta-ci-v">{{ agent_phone }}</span></div>
        {% if agent_email %}<div class="cta-ci"><span class="cta-ci-l">Email</span><span class="cta-ci-v">{{ agent_email }}</span></div>{% endif %}
        {% if agent_social %}<div class="cta-ci"><span class="cta-ci-l">Social</span><span class="cta-ci-v">{{ agent_social }}</span></div>{% endif %}
        {% if property_url %}<div class="cta-ci"><span class="cta-ci-l">Property Link</span><span class="cta-ci-v">{{ property_url }}</span></div>{% endif %}
      </div>
      {% if agent_tagline %}<p class="cta-sig">{{ agent_tagline }}</p>{% endif %}
    </div>

  </div>
</div>
{% endif %}

<div class="footer">Ariya Springs Pitch Generator &middot; Powered by Land Republic &middot; &copy; {{ year }}</div>
</body>
</html>
"""

# ── PDF BUILD FUNCTIONS ───────────────────────────────────────────────────────

def build_styles():
    return {
        "badge": ParagraphStyle("badge", fontName="Helvetica-Bold", fontSize=7.5,
            textColor=WHITE, backColor=ORANGE, alignment=TA_CENTER,
            spaceAfter=6, leading=12, leftIndent=0, rightIndent=0,
            borderPadding=(3, 8, 3, 8)),
        "h1": ParagraphStyle("h1", fontName="Times-Bold", fontSize=22,
            textColor=WHITE, alignment=TA_CENTER, spaceAfter=8, leading=28),
        "h1_sub": ParagraphStyle("h1_sub", fontName="Helvetica", fontSize=10,
            textColor=colors.HexColor("#B8CCA0"), alignment=TA_CENTER, spaceAfter=0, leading=15),
        "section_label": ParagraphStyle("section_label", fontName="Helvetica-Bold", fontSize=7,
            textColor=ORANGE, alignment=TA_LEFT, spaceAfter=4, leading=10, tracking=80),
        "h2": ParagraphStyle("h2", fontName="Times-Bold", fontSize=15,
            textColor=DARK_GREEN, alignment=TA_LEFT, spaceAfter=6, leading=20),
        "h2_dark": ParagraphStyle("h2_dark", fontName="Times-Bold", fontSize=15,
            textColor=WHITE, alignment=TA_LEFT, spaceAfter=6, leading=20),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5,
            textColor=colors.HexColor("#222222"), alignment=TA_JUSTIFY, spaceAfter=6, leading=15),
        "body_dark": ParagraphStyle("body_dark", fontName="Helvetica", fontSize=9.5,
            textColor=colors.HexColor("#D8E8CC"), alignment=TA_JUSTIFY, spaceAfter=6, leading=15),
        "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8,
            textColor=colors.HexColor("#555555"), alignment=TA_LEFT, leading=12),
        "small_dark": ParagraphStyle("small", fontName="Helvetica", fontSize=8,
            textColor=colors.HexColor("#99BB88"), alignment=TA_LEFT, leading=12),
        "cta_h": ParagraphStyle("cta_h", fontName="Times-Bold", fontSize=16,
            textColor=ORANGE, alignment=TA_CENTER, spaceAfter=8, leading=22),
        "cta_body": ParagraphStyle("cta_body", fontName="Helvetica", fontSize=9.5,
            textColor=colors.HexColor("#D8E8CC"), alignment=TA_CENTER, spaceAfter=6, leading=15),
        "sig": ParagraphStyle("sig", fontName="Helvetica-Oblique", fontSize=8,
            textColor=colors.HexColor("#8AAA70"), alignment=TA_CENTER, leading=12),
        "acct": ParagraphStyle("acct", fontName="Helvetica", fontSize=8,
            textColor=colors.HexColor("#B8CCA0"), alignment=TA_CENTER, leading=12),
        "url": ParagraphStyle("url", fontName="Helvetica-Oblique", fontSize=8.5,
            textColor=colors.HexColor("#8AAA70"), alignment=TA_CENTER),
        "tbl_label": ParagraphStyle("tbl_label", fontName="Helvetica-Bold", fontSize=8,
            textColor=FOREST, leading=12),
        "tbl_body": ParagraphStyle("tbl_body", fontName="Helvetica", fontSize=8.5,
            textColor=colors.HexColor("#222222"), leading=13),
        "risk_body": ParagraphStyle("risk_body", fontName="Helvetica", fontSize=8.5,
            textColor=colors.HexColor("#333333"), leading=13),
    }


def _wrap(elems, bg, top_rule=None):
    tbl = Table([[elems]], colWidths=[W - 50 * mm])
    style = [
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("TOPPADDING", (0, 0), (-1, -1), 16),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
    ]
    if top_rule:
        style.append(("LINEABOVE", (0, 0), (-1, 0), 3, top_rule))
    tbl.setStyle(TableStyle(style))
    return tbl


def make_hero(styles, title, first_name, occupation, goal_label):
    elems = []
    inner = []
    inner.append(Paragraph("LAND REPUBLIC · ARIYA SPRINGS · IDO, IBADAN", styles["badge"]))
    inner.append(Spacer(1, 6))
    inner.append(Paragraph(f"{title} {first_name},<br/>Ibadan's Next Frontier Is Already Funded.", styles["h1"]))
    inner.append(Spacer(1, 4))
    inner.append(Paragraph(
        f"Ariya Springs, Ido, Ibadan, is for someone like you — a {occupation} whose primary focus is to {goal_label.lower()}.",
        styles["h1_sub"]
    ))
    elems.append(_wrap(inner, DARK_GREEN, ORANGE))
    return elems


def make_stats_bar(styles):
    stats = [
        ("N1.5M", "Entry (300 SQM)"),
        ("34%",   "Target IRR 5yr"),
        ("C of O","Title Security"),
        ("3.49%", "Ibadan Growth p.a."),
        ("28M+",  "Nigeria Housing Deficit"),
    ]
    tbl_data = [[
        Paragraph(f'<font size="16"><b>{v}</b></font><br/><font size="7">{l}</font>', ParagraphStyle(
            "stat", fontName="Helvetica", textColor=DARK_GREEN, alignment=TA_CENTER, leading=18))
        for v, l in stats
    ]]
    col_w = (W - 50 * mm) / len(stats)
    tbl = Table(tbl_data, colWidths=[col_w] * len(stats))
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ORANGE),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LINEBEFORE", (1, 0), (-1, -1), 0.5, colors.HexColor("#2A3D1E")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return [tbl]


def make_investment_brief(styles, title, first_name, goal, goal_label, profile):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Is Why This Is the Right Moment", styles["section_label"]))
    inner.append(Paragraph("The Case for Ariya Springs", styles["h2"]))
    inner.append(Paragraph(GOAL_PARAGRAPHS.get(goal, GOAL_PARAGRAPHS["invest"]), styles["body"]))
    elems.append(_wrap(inner, CREAM))
    return elems


def make_ido_story(styles, title, first_name):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Is What Changed in Ido", styles["section_label"]))
    inner.append(Paragraph("Ido Was Not Overlooked. It Was Early.", styles["h2"]))
    inner.append(Paragraph(
        "For most of the 2000s and early 2010s, Ido was filed under \"noted, not now\" by most real estate investors. "
        "Land sold for well under N500,000 per plot. The perception was distance. The reality was timing. "
        "What kept Ido at low prices was not a lack of fundamentals. It was a lack of infrastructure to unlock them. "
        "That infrastructure has now arrived in layers, and each layer has moved prices upward.",
        styles["body"]
    ))
    inner.append(Spacer(1, 8))

    timeline = [
        ["YEAR", "EVENT", "IMPACT ON IDO LAND"],
        ["2019", "Pre-Infrastructure Era", "Plots below N500K–N800K in scattered estates. No formal corridor activity."],
        ["2021", "Lagos–Ibadan SGR Commissioned", "Omi-Adio/Ido Station opens. Lagos commute drops to under 2 hrs. Station-area prices begin moving immediately."],
        ["2023", "Developer Influx Begins", "Formal estate launches multiply in the Ido-Omi-Adio corridor. C of O plot prices trend toward N1M–N1.5M range. Comparable Ibadan peri-urban zones double in 3 years (NaijaEstate field data)."],
        ["2025", "State Formalises Land in Ido", "Oyo State records notable uptick in documented land allocations across Ido and Egbeda. Omonile risk structurally reduced."],
        ["2026", "Airport Upgrade Targets International", "Samuel Ladoke Akintola Airport runway extended. Capacity from 100K to 1M passengers/yr. First Hajj flight from Ibadan. Site is 22km from airport."],
    ]

    col_w = [(W - 50 * mm) * r for r in [0.1, 0.28, 0.62]]
    tbl = Table(timeline, colWidths=col_w)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
        ("TEXTCOLOR", (0, 0), (-1, 0), ORANGE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [CREAM, WHITE]),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 8),
        ("TEXTCOLOR", (0, 1), (0, -1), ORANGE),
        ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 1), (0, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#C8DDB8")),
    ]))
    inner.append(tbl)
    elems.append(_wrap(inner, WHITE))
    return elems


def make_location_section(styles, title, first_name):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Is the Location Picture", styles["section_label"]))
    inner.append(Paragraph("Ido, Ibadan: What the Data Shows", styles["h2"]))

    data = [
        ["PARAMETER", "DETAIL"],
        ["Full Address", "Ido LGA, Omi-Adio–Ido corridor, Ibadan, Oyo State, Nigeria"],
        ["Distance to Airport", "22km from Samuel Ladoke Akintola Airport (upgrading to international 2026)"],
        ["Distance to City Centre", "28km from Ibadan central business district"],
        ["Railway Access", "8km to Omi-Adio Station – Lagos-Ibadan SGR (operational June 2021)"],
        ["Road Access", "Omi-Adio Road, Lagos-Ibadan Expressway, Akala Expressway"],
        ["Nearby Institutions", "The Polytechnic, Ibadan Ido Campus (consistent rental demand driver)"],
        ["LGA Land Area", "1,017 km² — largest underdeveloped peri-urban LGA in Ibadan metro"],
        ["Developable Land", "65%+ (derived savanna soil, excellent for construction)"],
        ["Ibadan Population (2025 est.)", "4.14 million — 3.49% annual growth (UN World Urbanisation Prospects)"],
        ["Oyo State RE Investment (5yr)", "N35 billion documented infrastructure spend"],
    ]
    col_w = [(W - 50 * mm) * r for r in [0.35, 0.65]]
    tbl = Table(data, colWidths=col_w)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
        ("TEXTCOLOR", (0, 0), (-1, 0), ORANGE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#EDF4E0"), WHITE]),
        ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 1), (-1, -1), 8.5),
        ("TEXTCOLOR", (0, 1), (0, -1), FOREST),
        ("TEXTCOLOR", (1, 1), (-1, -1), colors.HexColor("#222222")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#C8DDB8")),
    ]))
    inner.append(tbl)
    elems.append(_wrap(inner, CREAM))
    return elems


def make_plot_pricing(styles, plotsize, title, first_name):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Are the Plot Options and Pricing", styles["section_label"]))
    inner.append(Paragraph("Your Entry Points at Ariya Springs", styles["h2_dark"]))

    plot_data = [["PLOT TYPE", "SIZE", "PRICE", "PAYMENT PLAN"]]
    if plotsize in ("all", "starter"):
        plot_data.append(["Starter", "300 SQM (32ft × 100ft)", "N1,500,000", "Outright or 6-month interest-free (N1M deposit)"])
    if plotsize in ("all", "standard"):
        plot_data.append(["Standard", "500 SQM (50ft × 100ft)", "N2,500,000", "Outright or 6-month interest-free (N1M deposit)"])

    col_w = [(W - 50 * mm) * r for r in [0.18, 0.22, 0.22, 0.38]]
    tbl = Table(plot_data, colWidths=col_w)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ORANGE),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [FOREST, MID_GREEN]),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("TEXTCOLOR", (0, 1), (-1, -1), WHITE),
        ("FONTNAME", (2, 1), (2, -1), "Helvetica-Bold"),
        ("TEXTCOLOR", (2, 1), (2, -1), colors.HexColor("#F0C07A")),
        ("FONTSIZE", (2, 1), (2, -1), 11),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#1E2E14")),
    ]))
    inner.append(tbl)
    inner.append(Spacer(1, 10))

    docs_data = [
        ["WHAT YOU RECEIVE", "ACCOUNT DETAILS"],
        [
            "Certificate of Occupancy (C of O)\nProvisional Survey (in your name)\nDeed of Assignment\nAllocation Letter\nContract of Sale\nPayment Receipt",
            "Land Republic Limited\n78 Finance Company or 78 MFB\nAccount No: 0001549819"
        ],
    ]
    col_w2 = [(W - 50 * mm) * r for r in [0.55, 0.45]]
    tbl2 = Table(docs_data, colWidths=col_w2)
    tbl2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
        ("TEXTCOLOR", (0, 0), (-1, 0), ORANGE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#1E2E14")),
        ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#C8DDB8")),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 8.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("LINEBETWEEN", (0, 0), (-1, -1), 0.5, FOREST),
    ]))
    inner.append(tbl2)
    elems.append(_wrap(inner, DARK_GREEN, ORANGE))
    return elems


def make_why_it_works(styles, title, first_name):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Is the Investment Logic at a Glance", styles["section_label"]))
    inner.append(Paragraph("Five Reasons the Ariya Springs Thesis Holds", styles["h2"]))

    reasons = [
        ("01", "Multiple Infrastructure Triggers, Not a Single-Event Bet",
         "Railway (operational), Airport upgrade (in progress), Omi-Adio Road corridor, Formal land allocation push, Smart City programme. Five independent triggers are compressing simultaneously in one corridor."),
        ("02", "C of O Title on Entry, Not as a Promise",
         "Certificate of Occupancy is issued before sale. You are buying a fully documented asset from day one, not waiting for a title to process after payment."),
        ("03", "Largest Documented Discount to a Major Nigerian Metro",
         "N1.5M for 300 SQM in Ido vs N40M+ in Bodija, N80M+ in Gwarinpa, N200M+ in Lekki. The gap between Ido's price and its fundamentals is the investment thesis."),
        ("04", "Structural Housing Demand, Not Speculative Traffic",
         "Nigeria's housing deficit exceeds 28 million units. 700,000 new homes needed annually. Ibadan growing at 3.49% per year. Formal C of O estates in Ido are genuinely scarce relative to documented demand."),
        ("05", "Verified Developer, Full Compliance Stack",
         "CAC-registered (RC: 1866130), Delaware-incorporated, LASRERA-licensed, REDAN-registered, SCUML/EFCC compliant. This is institutional-grade credentialing, not a startup operating on social media trust."),
    ]

    for num, heading, desc in reasons:
        row_data = [[
            Paragraph(f'<font face="Times-Bold" size="20" color="#D4651A">{num}</font>', styles["body"]),
            [Paragraph(f'<b>{heading}</b>', styles["tbl_label"]),
             Paragraph(desc, styles["tbl_body"])]
        ]]
        r = Table(row_data, colWidths=[(W - 50 * mm) * r for r in [0.1, 0.9]])
        r.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#D8E8C0")),
        ]))
        inner.append(r)
    elems.append(_wrap(inner, CREAM))
    return elems


def make_corridor_comparison(styles, title, first_name):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Is How Comparable Corridors Have Performed", styles["section_label"]))
    inner.append(Paragraph("What Happens When Infrastructure Arrives", styles["h2_dark"]))

    data = [
        ["CORRIDOR", "TRIGGER EVENT", "5-YEAR APPRECIATION"],
        ["Epe, Lagos", "Lekki-Epe Expressway", "400 – 600%"],
        ["Ibeju-Lekki", "Dangote Refinery + Airport", "500 – 800%"],
        ["Mowe-Ofada, Ogun", "Lagos Rail + Road Access", "200 – 350%"],
        ["Ido, Ibadan (Projected)", "Railway + Airport", "250 – 500% (est.)"],
    ]
    col_w = [(W - 50 * mm) * r for r in [0.33, 0.34, 0.33]]
    tbl = Table(data, colWidths=col_w)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ORANGE),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -2), [colors.HexColor("#1E2E14"), colors.HexColor("#2A3D1E")]),
        ("BACKGROUND", (0, -1), (-1, -1), FOREST),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#D8E8CC")),
        ("TEXTCOLOR", (0, -1), (-1, -1), colors.HexColor("#F0C07A")),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#1E2E14")),
    ]))
    inner.append(tbl)
    inner.append(Spacer(1, 6))
    inner.append(Paragraph(
        "Indicative projections based on comparable peri-urban corridor performance, adjusted for Ibadan's lower base and documented infrastructure spend. Not guaranteed returns.",
        styles["small_dark"]
    ))
    elems.append(_wrap(inner, DARK_GREEN))
    return elems


def make_risk_table(styles, title, first_name):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Are the Risks and the Mitigants", styles["section_label"]))
    inner.append(Paragraph("An Honest Risk Assessment", styles["h2"]))

    risks = [
        ("Naira Depreciation", "MEDIUM", "Land is a naira asset in a naira economy. Nominal appreciation in infrastructure corridors has historically outpaced exchange rate movement."),
        ("Liquidity", "MEDIUM", "Ido is less liquid than Lagos prime residential. Resale window 3-12 months. This is a 3-7 year hold. Do not enter if you need capital within 12 months."),
        ("Infrastructure Delay", "MEDIUM", "Railway is already active. Airport is federal-funded. The appreciation thesis has five independent triggers, not a single-event dependency."),
        ("Policy / Government", "LOW", "C of O title survives gubernatorial transitions. Railway and airport are federal infrastructure. Land Republic holds full compliance stack."),
        ("Oversupply", "LOW", "Formal C of O estates in Ido remain genuinely scarce against a 28M-unit national deficit. Supply cannot outrun demand in a 3-7 year window."),
        ("Title / Documentation", "VERY LOW", "C of O issued before sale. Full documentation package at purchase. REDAN-registered, SCUML-compliant. No documentation gaps."),
    ]
    header = [
        Paragraph("RISK FACTOR", ParagraphStyle("rh", fontName="Helvetica-Bold", fontSize=7, textColor=ORANGE, leading=10)),
        Paragraph("LEVEL", ParagraphStyle("rh", fontName="Helvetica-Bold", fontSize=7, textColor=ORANGE, leading=10)),
        Paragraph("MITIGANT", ParagraphStyle("rh", fontName="Helvetica-Bold", fontSize=7, textColor=ORANGE, leading=10)),
    ]
    data = [header]
    for risk, level, mitigant in risks:
        badge_color = {"MEDIUM": "#3D5A2E", "LOW": "#D4651A", "VERY LOW": "#5A7A40"}.get(level, "#333")
        data.append([
            Paragraph(f"<b>{risk}</b>", styles["risk_body"]),
            Paragraph(f'<font color="{badge_color}"><b>{level}</b></font>', styles["risk_body"]),
            Paragraph(mitigant, styles["risk_body"]),
        ])
    col_w = [(W - 50 * mm) * r for r in [0.25, 0.12, 0.63]]
    tbl = Table(data, colWidths=col_w)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [CREAM, WHITE]),
        ("ALIGN", (1, 0), (1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#C8DDB8")),
    ]))
    inner.append(tbl)
    elems.append(_wrap(inner, WHITE))
    return elems


def make_cta(styles, agent_name, agent_phone, agent_email, property_url, agent_social, agent_tagline, title, first_name):
    elems = []
    inner = []
    inner.append(Paragraph(f"{title} {first_name}, Here Is the Next Step", styles["section_label"]))
    inner.append(Paragraph("The Window Is Open. The Infrastructure Is Already Moving.", styles["cta_h"]))
    inner.append(Paragraph(
        "Ariya means celebration. The best celebrations are planned in advance. Entry pricing at this level "
        "in a documented infrastructure corridor will not hold indefinitely. Allocation is limited. Reach out directly "
        "to reserve your plot, confirm documentation, or schedule a site inspection.",
        styles["cta_body"]
    ))
    inner.append(Spacer(1, 10))

    contact_rows = [["CONSULTANT", "PHONE"]]
    contact_vals = [agent_name, agent_phone]
    if agent_email:
        contact_rows[0].append("EMAIL")
        contact_vals.append(agent_email)
    if agent_social:
        contact_rows[0].append("SOCIAL")
        contact_vals.append(agent_social)
    contact_rows.append(contact_vals)

    col_w = [(W - 50 * mm) / len(contact_rows[0])] * len(contact_rows[0])
    ctbl = Table(contact_rows, colWidths=col_w)
    ctbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
        ("TEXTCOLOR", (0, 0), (-1, 0), ORANGE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 7),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#1E2E14")),
        ("TEXTCOLOR", (0, 1), (-1, -1), WHITE),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 1), (-1, -1), 9.5),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LINEAFTER", (0, 0), (-2, -1), 0.5, colors.HexColor("#3A5228")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    inner.append(ctbl)

    if property_url:
        inner.append(Spacer(1, 6))
        inner.append(Paragraph(
            property_url.replace("https://", "").replace("http://", "").rstrip("/"),
            styles["url"]
        ))
    inner.append(Spacer(1, 8))
    inner.append(Paragraph(
        "Account Name: Land Republic Limited  |  78 Finance Company or 78 MFB  |  Account No: 0001549819",
        styles["acct"]
    ))
    inner.append(Spacer(1, 8))
    inner.append(Paragraph(
        f"Prepared by {agent_name}"
        + (f"  |  {agent_social}" if agent_social else "")
        + (f"  |  {agent_tagline}" if agent_tagline else ""),
        styles["sig"]
    ))

    elems.append(_wrap(inner, FOREST, ORANGE))
    return elems


def build_pdf(form):
    title        = form.get("title", "Mr.")
    first_name   = form.get("first_name", "Valued Investor")
    occupation   = form.get("occupation", "Professional")
    goal         = form.get("goal", "invest")
    profile      = form.get("profile", "nigeria")
    plotsize     = form.get("plotsize", "all")
    agent_name   = form.get("agent_name", "Israel Toluwalope OLALEYE")
    agent_phone  = form.get("agent_phone", "+2349033499271")
    agent_email  = form.get("agent_email", "")
    property_url = form.get("property_url", "www.landrepublic.co/properties/ariya-springs")
    agent_social = form.get("agent_social", "")
    agent_tagline= form.get("agent_tagline", "")

    goal_label = GOAL_LABELS.get(goal, "Grow Capital Through Land Investment")

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=25 * mm, rightMargin=25 * mm,
        topMargin=18 * mm, bottomMargin=18 * mm,
        title=f"Ariya Springs Pitch - {title} {first_name}"
    )

    styles = build_styles()
    story  = []

    story += make_hero(styles, title, first_name, occupation, goal_label)
    story += make_stats_bar(styles)
    story += make_investment_brief(styles, title, first_name, goal, goal_label, profile)
    story += make_ido_story(styles, title, first_name)
    story += make_location_section(styles, title, first_name)
    story += make_plot_pricing(styles, plotsize, title, first_name)
    story += make_why_it_works(styles, title, first_name)
    story += make_corridor_comparison(styles, title, first_name)
    story += make_risk_table(styles, title, first_name)
    story += make_cta(styles, agent_name, agent_phone, agent_email, property_url, agent_social, agent_tagline, title, first_name)

    doc.build(story)
    buf.seek(0)
    return buf


# ── ROUTES ─────────────────────────────────────────────────────────────────────

@app.route("/", methods=["GET"])
def index():
    from datetime import datetime
    return render_template_string(
        HTML, preview=False, full_title="", hero_sub="",
        goal_para="", show_starter=True, show_standard=True,
        agent_name="", agent_phone="", agent_email="", property_url="",
        agent_social="", agent_tagline="", year=datetime.now().year
    )


@app.route("/generate", methods=["POST"])
def generate():
    from datetime import datetime
    form        = request.form
    action      = form.get("action", "pdf")
    title       = form.get("title", "Mr.")
    first_name  = form.get("first_name", "Valued Investor")
    occupation  = form.get("occupation", "Professional")
    goal        = form.get("goal", "invest")
    profile     = form.get("profile", "nigeria")
    plotsize    = form.get("plotsize", "all")
    agent_name  = form.get("agent_name", "Israel Toluwalope OLALEYE")
    agent_phone = form.get("agent_phone", "+2349033499271")
    agent_email = form.get("agent_email", "")
    property_url= form.get("property_url", "")
    agent_social= form.get("agent_social", "")
    agent_tagline= form.get("agent_tagline", "")

    goal_label   = GOAL_LABELS.get(goal, "Grow Capital Through Land Investment")
    full_title   = f"{title} {first_name}"
    hero_sub     = (
        f"Ariya Springs, Ido, Ibadan is for someone like you — a {occupation} "
        f"whose primary focus is to {goal_label.lower()}."
    )
    show_starter  = plotsize in ("all", "starter")
    show_standard = plotsize in ("all", "standard")

    if action == "preview":
        return render_template_string(
            HTML, preview=True,
            full_title=full_title,
            hero_sub=hero_sub,
            goal_para=GOAL_PARAGRAPHS.get(goal, GOAL_PARAGRAPHS["invest"]),
            show_starter=show_starter,
            show_standard=show_standard,
            agent_name=agent_name,
            agent_phone=agent_phone,
            agent_email=agent_email,
            property_url=property_url,
            agent_social=agent_social,
            agent_tagline=agent_tagline,
            year=datetime.now().year,
        )

    pdf_buf  = build_pdf(form)
    fn_clean = first_name.replace(" ", "_")
    filename = f"AriyaSprings_Pitch_{fn_clean}.pdf"
    return send_file(pdf_buf, as_attachment=True, download_name=filename, mimetype="application/pdf")


if __name__ == "__main__":
    print("\n" + "=" * 58)
    print("  ARIYA SPRINGS PITCH GENERATOR | LAND REPUBLIC")
    print("=" * 58)
    print("  Open on THIS device:  http://localhost:5002")
    print("=" * 58)
    print("  Press Ctrl+C to stop\n")
    app.run(debug=False, port=5002)
