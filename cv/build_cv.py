"""Rebuilds Timothy_Kerre_CV.pdf. Edit the text below and run:  python cv/build_cv.py"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, ListFlowable, ListItem, KeepTogether

OUT = Path(__file__).resolve().parent / "Timothy_Kerre_CV.pdf"
LINKEDIN = ""          # e.g. "linkedin.com/in/your-handle"  (leave empty to hide)
GREEN = colors.HexColor("#14463A")
name = ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=20, leading=26, textColor=GREEN, spaceAfter=2)
contact = ParagraphStyle("c", fontName="Helvetica", fontSize=9, textColor=colors.HexColor("#444444"), spaceAfter=3)
h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=10.5, textColor=GREEN, spaceBefore=7, spaceAfter=1)
body = ParagraphStyle("b", fontName="Helvetica", fontSize=9.2, leading=12)
role = ParagraphStyle("r", fontName="Helvetica-Bold", fontSize=9.4, leading=12, spaceBefore=3)
bul = ParagraphStyle("bl", parent=body, leading=11.6)

def section(t): return [Paragraph(t.upper(), h), HRFlowable(width="100%", thickness=0.7, color=GREEN, spaceAfter=3)]
def bullets(items): return ListFlowable([ListItem(Paragraph(i, bul), leftIndent=11) for i in items], bulletType="bullet", start="•", leftIndent=11, bulletFontSize=8)
def job(title, dates, items): return KeepTogether([Paragraph(f"{title} <font name='Helvetica' size='8.8' color='#555555'>| {dates}</font>", role), bullets(items)])

links = "github.com/kerre-star" + (f" | {LINKEDIN}" if LINKEDIN else "")
S = []
S += [Paragraph("TIMOTHY KERRE", name), Paragraph(f"Nairobi, Kenya | +254 743 206 865 | kerretimothy@gmail.com | {links}", contact)]
S += section("Professional Summary")
S += [Paragraph("Junior Data Analyst with a BSc in Analytical Chemistry and over a year of quality-control experience in food and packaging manufacturing. "
    "Trained in Python, SQL, pandas, statistics and dashboarding, and experienced in turning messy records into decisions. "
    "Brings a lab habit of validating data, keeping traceable records and escalating out-of-spec results early. "
    "Completed an end-to-end fintech analytics capstone (data audit, SQL, hypothesis testing, Looker Studio dashboard, executive summary).", body)]
S += section("Technical Skills")
S += [bullets([
    "<b>Analytics:</b> Python (pandas, NumPy, SciPy, Matplotlib), SQL (SQLite: joins, CTEs, window functions), Jupyter, Git/GitHub",
    "<b>Statistics:</b> hypothesis testing (chi-square), confidence intervals, A/B testing, cohort retention, RFM segmentation, KPI design",
    "<b>Data work:</b> data-quality auditing, cleaning pipelines, data validation, Excel, Looker Studio dashboards, data privacy (Kenya Data Protection Act)",
    "<b>Domain:</b> LIMS records, batch traceability, GMP, non-conformance tracking and root-cause follow-up"])]
S += section("Data Analytics Projects")
S += [Paragraph("PesaPap Growth Analytics: End-to-End Capstone <font name='Helvetica' size='8.8' color='#555555'>| Python, SQL, pandas, SciPy, Looker Studio | synthetic fintech data | github.com/kerre-star/plp-capstone-b-timothy-kerre</font>", role),
    bullets([
    "Audited 10,000 users and 95,655 raw transactions across six data-quality dimensions and built a reusable Python cleaning pipeline with a decision log, removing 3.4% invalid records and pseudonymising user IDs.",
    "Wrote 8 SQL queries (joins, GROUP BY/HAVING, window functions) and a chi-square test showing Referral users retain 29 percentage points more than Social users (p &lt; 0.001, 95% CI 26 to 32 pp).",
    "Quantified a budget-shift recommendation worth about KES 4.8M more 90-day GMV per 1,000 signups moved, and flagged 1,017 at-risk users holding 12% of GMV for a win-back campaign.",
    "Delivered a Looker Studio dashboard, 10-slide deck, executive summary and Excel stakeholder report for a Head of Growth audience."]),
    Spacer(1, 3),
    Paragraph("PesaPap Onboarding Experiment and KPI Scorecard <font name='Helvetica' size='8.8' color='#555555'>| Python, SQL, pandas, SciPy | synthetic fintech data | github.com/kerre-star/plp-da-a7-pesapap-growth-analytics</font>", role),
    bullets([
    "Found and quantified a data-integrity issue (31% of 12,000 transactions dated before user signup), excluded them with documented justification and prevented about KES 5M of overstated GMV.",
    "Analysed a 3,000-user A/B test with a chi-square test: the simplified sign-up screen lifted conversion from 10.5% to 13.8% (+32% relative, p = 0.005, 95% CI +1.0 to +5.7 pp).",
    "Built a KPI scorecard, RFM segments and a cohort retention table in SQL, and wrote a one-page growth memo recommending a staged rollout."])]
S += section("Experience")
S += [job("Administrative Aide to the Counselor for the Baha'is in Kenya", "Jan 2026 – Present", [
        "Handle correspondence, scheduling and filing for the Counselor's office, and keep records and follow up on outstanding items."]),
      job("Quality Controller, Bobmill Industries", "Jul 2025 – Jan 2026", [
        "Checked printed products on the line for colour match, adhesion and alignment before they moved to the next stage.",
        "Adjusted ink viscosity and machine settings when samples drifted out of spec.",
        "Wrote up non-conformances and gave same-shift feedback to the line team, which cut how often the same defect came back."]),
      job("Lab Sampler / Quality Technician, West Kenya Sugar, Naitiri Unit", "May 2024 – Jun 2025", [
        "Pulled in-process samples at several points on the line and ran pH, Brix and purity tests.",
        "Logged results into LIMS so production could adjust in real time instead of waiting for end-of-shift reports.",
        "Escalated out-of-spec results straight to the shift supervisor, and followed GMP procedures to avoid cross-contamination."]),
      job("Earlier roles", "2023 – 2024", [
        "<b>Sales Promoter, J-Wines (Jan–May 2024):</b> checked display stock for packaging defects and storage conditions.",
        "<b>Digitisation Agent, Bungoma Law Courts (Jun–Sep 2023):</b> audited digitised court documents for legibility and correct filing.",
        "<b>Industrial Attaché, Nzoia Sugar Company (Jun 2023):</b> monitored juice quality and lime dosing; calibrated and operated lab equipment."])]
S += section("Education")
S += [Paragraph("<b>Data Analytics Programme, PLP Academy</b> | 2026: Python, SQL, statistics, visualisation, capstone project", body),
      Paragraph("<b>BSc Analytical Chemistry</b> (Second Class Honours, Upper Division), Kisii University | 2018 – 2023", body),
      Paragraph("Final-year project: characterisation of phytochemicals in the seeds of ripe Kei apples (Dovyalis caffra).", body),
      Paragraph("<b>KCSE</b>, Grade B (Plain), Friends Secondary Iwanda Boys | 2015 – 2018", body)]
S += section("Certifications")
S += [Paragraph("<b>Effective Leadership</b>, WorldClass Education Hub | 2026", body)]
S += section("References")
S += [Paragraph("Available on request.", body)]
SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=16*mm, rightMargin=16*mm, topMargin=13*mm, bottomMargin=12*mm,
                  title="Timothy Kerre CV", author="Timothy Kerre").build(S)
print("wrote", OUT)
