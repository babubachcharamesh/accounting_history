import streamlit as st
import pandas as pd

st.set_page_config(page_title="Accounting Through the Ages", page_icon="📊", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700;900&family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@400;700;900&display=swap');
.main { background: linear-gradient(135deg, #0a0a1a 0%, #1a1a3a 50%, #0f0f2f 100%); }
#MainMenu, footer { visibility: hidden; }
header { background: transparent !important; }
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #0a0a1a; }
::-webkit-scrollbar-thumb { background: linear-gradient(180deg, #FF6B6B, #4ECDC4, #45B7D1); border-radius: 4px; }
.main-title { font-family: Cinzel, serif; font-size: 3.5rem; font-weight: 900; background: linear-gradient(135deg, #FF6B6B, #4ECDC4, #45B7D1, #96CEB4, #FFEAA7, #DDA0DD, #FDCB6E, #E17055); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; text-align: center; margin-bottom: 0.5rem; letter-spacing: 2px; }
.subtitle { font-family: Inter, sans-serif; font-size: 1.2rem; color: #a0a0c0; text-align: center; margin-bottom: 2rem; font-weight: 300; letter-spacing: 3px; text-transform: uppercase; }
.era-card { background: linear-gradient(145deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0.02) 100%); border: 1px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 25px; margin: 15px 0; backdrop-filter: blur(10px); transition: all 0.4s ease; position: relative; overflow: hidden; }
.era-card::before { content: ""; position: absolute; top: 0; left: 0; right: 0; height: 4px; background: linear-gradient(90deg, var(--era-color), transparent); }
.era-card:hover { transform: translateY(-5px); box-shadow: 0 20px 40px rgba(0,0,0,0.4); border-color: var(--era-color); }
.era-title { font-family: Playfair Display, serif; font-size: 1.8rem; font-weight: 700; color: var(--era-color); margin-bottom: 5px; }
.era-period { font-family: Inter, sans-serif; font-size: 0.9rem; color: #8888aa; font-weight: 500; letter-spacing: 2px; text-transform: uppercase; }
.era-description { font-family: Inter, sans-serif; font-size: 0.95rem; color: #b0b0d0; margin-top: 10px; line-height: 1.6; }
.event-card { background: linear-gradient(145deg, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0.1) 100%); border-left: 4px solid var(--event-color); border-radius: 0 15px 15px 0; padding: 20px; margin: 10px 0; transition: all 0.3s ease; }
.event-card:hover { background: linear-gradient(145deg, rgba(0,0,0,0.4) 0%, rgba(0,0,0,0.2) 100%); transform: translateX(10px); }
.event-year { font-family: Cinzel, serif; font-size: 1.1rem; color: var(--event-color); font-weight: 700; letter-spacing: 1px; }
.event-title { font-family: Playfair Display, serif; font-size: 1.3rem; color: #ffffff; font-weight: 700; margin: 5px 0; }
.event-detail { font-family: Inter, sans-serif; font-size: 0.9rem; color: #a0a0c0; line-height: 1.6; }
.event-significance { font-family: Inter, sans-serif; font-size: 0.85rem; color: var(--event-color); font-weight: 600; margin-top: 8px; padding: 5px 10px; background: rgba(255,255,255,0.05); border-radius: 8px; display: inline-block; }
.contributor-card { background: linear-gradient(145deg, rgba(255,255,255,0.03) 0%, rgba(255,255,255,0.01) 100%); border: 1px solid rgba(255,255,255,0.08); border-radius: 15px; padding: 20px; margin: 10px 0; transition: all 0.3s ease; position: relative; }
.contributor-card:hover { border-color: rgba(255,255,255,0.2); transform: scale(1.02); box-shadow: 0 10px 30px rgba(0,0,0,0.3); }
.contributor-name { font-family: Playfair Display, serif; font-size: 1.2rem; color: #ffffff; font-weight: 700; }
.contributor-era { font-family: Inter, sans-serif; font-size: 0.8rem; color: #8888aa; text-transform: uppercase; letter-spacing: 1px; }
.contributor-contribution { font-family: Inter, sans-serif; font-size: 0.9rem; color: #b0b0d0; margin-top: 8px; line-height: 1.5; }
.trend-card { background: linear-gradient(145deg, rgba(78,205,196,0.1) 0%, rgba(69,183,209,0.05) 100%); border: 1px solid rgba(78,205,196,0.2); border-radius: 20px; padding: 25px; margin: 15px 0; transition: all 0.4s ease; position: relative; overflow: hidden; }
.trend-card::after { content: ""; position: absolute; bottom: 0; right: 0; width: 100px; height: 100px; background: radial-gradient(circle, rgba(78,205,196,0.2) 0%, transparent 70%); border-radius: 50%; }
.trend-card:hover { transform: translateY(-5px); box-shadow: 0 15px 35px rgba(78,205,196,0.2); border-color: rgba(78,205,196,0.4); }
.trend-title { font-family: Playfair Display, serif; font-size: 1.4rem; color: #4ECDC4; font-weight: 700; }
.trend-timeline { font-family: Inter, sans-serif; font-size: 0.85rem; color: #45B7D1; font-weight: 600; letter-spacing: 1px; }
.stat-box { background: linear-gradient(145deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0.02) 100%); border-radius: 15px; padding: 20px; text-align: center; border: 1px solid rgba(255,255,255,0.08); transition: all 0.3s ease; }
.stat-box:hover { border-color: rgba(255,255,255,0.2); transform: translateY(-3px); }
.stat-number { font-family: Cinzel, serif; font-size: 2.5rem; font-weight: 900; color: #FFEAA7; }
.stat-label { font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa; margin-top: 5px; }
.section-header { font-family: Cinzel, serif; font-size: 2.2rem; font-weight: 700; color: #ffffff; text-align: center; margin: 40px 0 20px 0; position: relative; padding-bottom: 15px; }
.section-header::after { content: ""; position: absolute; bottom: 0; left: 50%; transform: translateX(-50%); width: 100px; height: 3px; background: linear-gradient(90deg, transparent, #4ECDC4, transparent); }
.badge { display: inline-block; padding: 4px 12px; border-radius: 20px; font-family: Inter, sans-serif; font-size: 0.75rem; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; }
.badge-revolutionary { background: rgba(255,107,107,0.2); color: #FF6B6B; border: 1px solid rgba(255,107,107,0.3); }
.badge-high { background: rgba(78,205,196,0.2); color: #4ECDC4; border: 1px solid rgba(78,205,196,0.3); }
.badge-moderate { background: rgba(253,203,110,0.2); color: #FDCB6E; border: 1px solid rgba(253,203,110,0.3); }
.progress-container { background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px; overflow: hidden; margin: 10px 0; }
.progress-bar { height: 100%; border-radius: 10px; transition: width 1s ease; }
.quote-block { border-left: 4px solid #4ECDC4; padding: 20px 25px; margin: 20px 0; background: linear-gradient(90deg, rgba(78,205,196,0.05) 0%, transparent 100%); font-family: Playfair Display, serif; font-size: 1.1rem; color: #d0d0e0; font-style: italic; line-height: 1.8; }
.quote-author { font-family: Inter, sans-serif; font-size: 0.85rem; color: #4ECDC4; font-style: normal; margin-top: 10px; font-weight: 600; }
.app-footer { text-align: center; padding: 40px 20px; margin-top: 60px; border-top: 1px solid rgba(255,255,255,0.1); font-family: Inter, sans-serif; font-size: 0.85rem; color: #666688; }
@media (max-width: 768px) { .main-title { font-size: 2rem; } .section-header { font-size: 1.5rem; } }
</style>
""", unsafe_allow_html=True)


# ============================================================
# DATA STRUCTURES
# ============================================================

ERAS = [
    {
        "id": "ancient",
        "title": "Ancient Era",
        "period": "7500 BCE - 500 CE",
        "color": "#FF6B6B",
        "icon": "🏺",
        "description": "The dawn of record-keeping, where accounting and writing evolved together",
        "events": [
            {
                "year": "7500 BCE",
                "title": "Mesopotamian Clay Tokens",
                "detail": "Small clay objects used as counters to track commodities like food, clothing, and labor. These tokens represent humanity's first attempt at systematic economic record-keeping.",
                "significance": "Accounting and writing evolved side by side",
                "location": "Mesopotamia",
                "artifacts": "Clay tokens with geometric shapes"
            },
            {
                "year": "5300 BCE",
                "title": "Egyptian Bone Labels",
                "detail": "Bone labels attached to bags of oil and linen in King Scorpion I's tomb, inscribed with inventory marks describing owners, amounts, and suppliers.",
                "significance": "Earliest known precursors to modern counting systems",
                "location": "Egypt",
                "artifacts": "Bone labels from Tomb U-j"
            },
            {
                "year": "3000 BCE",
                "title": "Egyptian Taxation System (Shemsu Hor)",
                "detail": "The 'Following of Horus' - a biennial census of cattle and gold for taxation purposes. Irregularities discovered by auditors could result in severe penalties including fines, mutilation, or death.",
                "significance": "First systematic taxation and audit system",
                "location": "Ancient Egypt",
                "artifacts": "Papyrus tax records"
            },
            {
                "year": "2000 BCE",
                "title": "Mesopotamian Cuneiform Records",
                "detail": "Mesopotamian scribes inscribed detailed transaction records onto clay tablets, tracking agricultural surpluses, taxes, and trade goods. Complex marking systems evolved from simple tokens.",
                "significance": "Birth of written accounting records",
                "location": "Mesopotamia",
                "artifacts": "Clay tablets from Ur"
            },
            {
                "year": "4th-2nd c. BCE",
                "title": "Kautilya's Arthashastra",
                "detail": "The most sophisticated ancient accounting treatise. Kautilya (Chanakya) established principles of treasury management, taxation, auditing, and fraud prevention for the Maurya Empire. The text describes double-entry precursors, segregation of duties, 15 categories of expenditure, daily/monthly/annual verification cycles, and using secret agents to verify accountant integrity.",
                "significance": "Comprehensive governance and accounting framework",
                "location": "Ancient India",
                "artifacts": "Arthashastra manuscript"
            },
            {
                "year": "625 BCE - 476 CE",
                "title": "Roman Empire Financial Records",
                "detail": "The 'Deeds of Divine Augustus' - comprehensive records of public finances including taxes, construction expenditures, religious offerings, and entertainment spending. Roman emperors used accounting information for strategic planning and decision-making.",
                "significance": "State-level financial management and strategic accounting",
                "location": "Roman Empire",
                "artifacts": "Res Gestae Divi Augusti"
            },
        ]
    },
    {
        "id": "medieval",
        "title": "Medieval & Renaissance",
        "period": "500 - 1600 CE",
        "color": "#4ECDC4",
        "icon": "📖",
        "description": "The birth of double-entry bookkeeping and the codification of modern accounting",
        "events": [
            {
                "year": "11th c. CE",
                "title": "Korean Four-Element Bookkeeping",
                "detail": "An early form of double-entry record-keeping developed in Korea, representing one of the first systematic approaches to tracking both sides of transactions.",
                "significance": "Precursor to modern double-entry system",
                "location": "Korea",
                "artifacts": "Historical ledgers"
            },
            {
                "year": "1458",
                "title": "Cotrugli's Della Mercatura",
                "detail": "Benedetto Cotrugli, a Ragusan merchant, first described the double-entry system in his manuscript 'Della mercatura e del mercante perfetto'. He detailed how Venetian merchants tracked both debits and credits, establishing the foundation for modern bookkeeping.",
                "significance": "First written description of double-entry bookkeeping",
                "location": "Ragusa (Dubrovnik)",
                "artifacts": "Della mercatura e del mercante perfetto"
            },
            {
                "year": "1494",
                "title": "Pacioli's Summa de Arithmetica",
                "detail": "Luca Pacioli published a 27-page treatise 'Particularis de Computis et Scripturis' that codified the double-entry system. Introduced the accounting cycle (Memorandum to Journal to Ledger), balance sheets, income statements, trial balances, and standardized terminology: assets, liabilities, capital, income, and expenses. Pacioli also taught Leonardo da Vinci mathematics of perspective.",
                "significance": "Birth of modern accounting as we know it",
                "location": "Venice, Italy",
                "artifacts": "Summa de Arithmetica"
            },
        ]
    },
    {
        "id": "early_modern",
        "title": "Early Modern Period",
        "period": "1600 - 1900",
        "color": "#45B7D1",
        "icon": "⚖️",
        "description": "Professionalization begins and accounting enters the industrial age",
        "events": [
            {
                "year": "1780",
                "title": "Wade's Auditing Practice",
                "detail": "Josiah Wade founded Tribe Clarke & Co in the UK, specializing in auditing merchant accounts. The word 'audit' derives from Latin 'audire' (to hear) - reflecting medieval practices where bailiffs orally reported financial accounts to lords.",
                "significance": "Birth of professional auditing",
                "location": "United Kingdom",
                "artifacts": "Early audit reports"
            },
            {
                "year": "1831",
                "title": "UK Bankruptcy Act",
                "detail": "The Act officially listed merchants, bankers, and accountants as qualified to perform audits, giving accounting legal recognition as a profession for the first time.",
                "significance": "Legal recognition of accounting profession",
                "location": "United Kingdom",
                "artifacts": "Bankruptcy Act 1831"
            },
            {
                "year": "1887",
                "title": "AAPA Founded",
                "detail": "The American Association of Public Accountants (AAPA) was founded - predecessor to the AICPA. Marked the beginning of organized professional accounting in America, with 31 founding members.",
                "significance": "First national accounting organization in US",
                "location": "United States",
                "artifacts": "AAPA charter"
            },
            {
                "year": "1896",
                "title": "First CPA Law",
                "detail": "New York State passed the first CPA licensing law, officially establishing public accounting as a governmentally recognized profession requiring specialized knowledge and examination.",
                "significance": "Governmental recognition of accounting expertise",
                "location": "New York, USA",
                "artifacts": "NY CPA Licensing Act"
            },
        ]
    },
    {
        "id": "professionalization",
        "title": "Professionalization Era",
        "period": "1900 - 1929",
        "color": "#96CEB4",
        "icon": "🎓",
        "description": "Accounting enters universities and becomes a rigorous academic discipline",
        "events": [
            {
                "year": "1900",
                "title": "NYU School of Commerce",
                "detail": "New York University establishes the School of Commerce, the first business school, legitimizing accounting in higher education and creating the academic foundation for the profession.",
                "significance": "Accounting enters formal academia",
                "location": "New York, USA",
                "artifacts": "University curricula"
            },
            {
                "year": "1903",
                "title": "US Steel Audited Statements",
                "detail": "US Steel publishes the first major audited financial statements. Price Waterhouse provided assurance they were 'audited and found correct' - setting the standard for independent verification of corporate financials.",
                "significance": "First major corporate audit",
                "location": "United States",
                "artifacts": "US Steel annual report"
            },
            {
                "year": "1912",
                "title": "Montgomery's Auditing Theory",
                "detail": "Robert H. Montgomery publishes 'Auditing Theory and Practice', a landmark text that remained influential through 13 editions and became the bible of auditing professionals worldwide.",
                "significance": "Definitive auditing textbook",
                "location": "United States",
                "artifacts": "Auditing Theory and Practice"
            },
            {
                "year": "1913",
                "title": "Federal Income Tax (16th Amendment)",
                "detail": "The 16th Amendment establishes permanent federal income tax in the US, dramatically expanding demand for accountants and creating the tax accounting specialty that would become a major revenue source for the profession.",
                "significance": "Birth of tax accounting profession",
                "location": "United States",
                "artifacts": "16th Amendment"
            },
            {
                "year": "1916",
                "title": "American Accounting Association",
                "detail": "William A. Paton co-founds the AAA to advance accounting thought and education. The organization becomes the premier academic accounting body, publishing research and setting educational standards.",
                "significance": "Academic accounting organization established",
                "location": "United States",
                "artifacts": "AAA founding documents"
            },
            {
                "year": "1926",
                "title": "The Accounting Review",
                "detail": "Paton establishes 'The Accounting Review', the oldest scholarly accounting journal, creating a venue for rigorous academic research and elevating accounting to a true scholarly discipline.",
                "significance": "First scholarly accounting journal",
                "location": "United States",
                "artifacts": "The Accounting Review Vol. 1"
            },
        ]
    },
    {
        "id": "regulatory",
        "title": "Regulatory Era",
        "period": "1929 - 1950",
        "color": "#FFEAA7",
        "icon": "📋",
        "description": "The Great Depression forces government oversight and standardized reporting",
        "events": [
            {
                "year": "1929",
                "title": "Stock Market Crash",
                "detail": "The crash exposes massive accounting failures and lack of transparency. Companies had been reporting inflated earnings and hiding liabilities, destroying investor confidence and triggering the Great Depression.",
                "significance": "Catalyst for accounting reform",
                "location": "United States",
                "artifacts": "Market crash records"
            },
            {
                "year": "1933-34",
                "title": "Securities Acts & SEC",
                "detail": "The Securities Act of 1933 and Securities Exchange Act of 1934 create the SEC to oversee financial reporting, mandating audited financial statements for public companies and requiring disclosure of material information.",
                "significance": "Government oversight of financial reporting",
                "location": "United States",
                "artifacts": "Securities Acts"
            },
            {
                "year": "1935",
                "title": "Blough at SEC",
                "detail": "Carman G. Blough becomes the SEC's first Chief Accountant. His Accounting Series Release No. 4 (1938) declares that statements without 'substantial authoritative support' are presumed misleading - forcing the profession to standardize practices.",
                "significance": "Foundation of modern GAAP",
                "location": "Washington DC, USA",
                "artifacts": "ASR No. 4"
            },
            {
                "year": "1936",
                "title": "AIA & ASCPA Merge",
                "detail": "The American Institute of Accountants merges with the American Society of Certified Public Accountants to form a unified national body, strengthening the profession's voice and standard-setting authority.",
                "significance": "Professional unification",
                "location": "United States",
                "artifacts": "Merger documents"
            },
            {
                "year": "1940",
                "title": "Paton & Littleton Monograph",
                "detail": "William A. Paton and A.C. Littleton publish 'An Introduction to Corporate Accounting Standards', establishing the conceptual framework for modern financial reporting that would guide accounting thought for decades.",
                "significance": "Conceptual foundation for GAAP",
                "location": "United States",
                "artifacts": "Corporate Accounting Standards"
            },
            {
                "year": "1941",
                "title": "Institute of Internal Auditors",
                "detail": "The IIA is founded to establish standards and practices for internal auditing, creating a separate but complementary profession to external auditing with its own body of knowledge and certification.",
                "significance": "Internal auditing recognized as profession",
                "location": "United States",
                "artifacts": "IIA founding charter"
            },
        ]
    },
    {
        "id": "standardization",
        "title": "Standardization Era",
        "period": "1950 - 2000",
        "color": "#DDA0DD",
        "icon": "📊",
        "description": "FASB, GAAP, and the technological revolution transform accounting",
        "events": [
            {
                "year": "1950",
                "title": "Accounting Hall of Fame",
                "detail": "The Accounting Hall of Fame is established at Ohio State University to recognize outstanding contributors to the accounting profession and education, creating a lasting legacy for accounting pioneers.",
                "significance": "Recognition of accounting excellence",
                "location": "Ohio State University, USA",
                "artifacts": "Hall of Fame inductees"
            },
            {
                "year": "1952",
                "title": "IBM Commercial Computer",
                "detail": "IBM introduces the first vacuum-tube computer for business use, beginning the automation of accounting calculations and data processing that would eventually revolutionize the entire profession.",
                "significance": "Computerization of accounting begins",
                "location": "United States",
                "artifacts": "IBM 701 computer"
            },
            {
                "year": "1957",
                "title": "AICPA Established",
                "detail": "The American Institute of Accountants is renamed the American Institute of Certified Public Accountants (AICPA), reflecting the growing importance and recognition of the CPA designation.",
                "significance": "Modern professional organization formed",
                "location": "United States",
                "artifacts": "AICPA charter"
            },
            {
                "year": "1973",
                "title": "FASB Established",
                "detail": "The Financial Accounting Standards Board replaces the APB as the independent standard-setting body. FASB's 10 principles (regularity, consistency, sincerity, permanence, non-compensation, prudence, continuity, periodicity, materiality, utmost good faith) become the bedrock of GAAP.",
                "significance": "Independent standard-setting authority",
                "location": "United States",
                "artifacts": "FASB Conceptual Framework"
            },
            {
                "year": "1987",
                "title": "Paton: Educator of the Century",
                "detail": "William A. Paton is named AICPA 'Educator of the Century' for his revolutionary argument that economic factors (inflation, interest rates) must inform financial statements, not just historical asset listings.",
                "significance": "Greatest accounting educator recognized",
                "location": "United States",
                "artifacts": "Educator of the Century award"
            },
        ]
    },
    {
        "id": "globalization",
        "title": "Globalization Era",
        "period": "2000 - 2010",
        "color": "#FDCB6E",
        "icon": "🌍",
        "description": "IFRS, Sarbanes-Oxley, and the push for global accounting standards",
        "events": [
            {
                "year": "2001",
                "title": "IFRS Established",
                "detail": "The International Accounting Standards Board (IASB) establishes IFRS to create a single global accounting framework. Most of the world adopts it, though the US maintains GAAP, creating a dual-system world.",
                "significance": "Global accounting standards movement",
                "location": "Global",
                "artifacts": "IFRS standards"
            },
            {
                "year": "2002",
                "title": "Sarbanes-Oxley Act",
                "detail": "Enacted after Enron and WorldCom scandals. Introduces PCAOB, stricter auditor independence, CEO/CFO certification of financial statements, enhanced internal controls (Section 404), and whistleblower protections.",
                "significance": "Most significant accounting reform since 1930s",
                "location": "United States",
                "artifacts": "Sarbanes-Oxley Act"
            },
            {
                "year": "2006",
                "title": "XBRL Digital Reporting",
                "detail": "XBRL (eXtensible Business Reporting Language) is introduced, enabling machine-readable financial statements and beginning the digitization of financial reporting that would enable AI analysis.",
                "significance": "Machine-readable financial data",
                "location": "Global",
                "artifacts": "XBRL taxonomy"
            },
        ]
    },
    {
        "id": "digital",
        "title": "Digital Transformation",
        "period": "2010 - Present",
        "color": "#E17055",
        "icon": "💻",
        "description": "AI, cloud computing, and real-time reporting revolutionize the profession",
        "events": [
            {
                "year": "2015",
                "title": "Rules-Based Automation",
                "detail": "Automation begins transforming data entry and transaction matching. Cloud accounting software (QuickBooks Online, Xero) gains mainstream adoption, enabling real-time financial visibility for small businesses.",
                "significance": "Automation of routine accounting tasks",
                "location": "Global",
                "artifacts": "Cloud accounting platforms"
            },
            {
                "year": "2017",
                "title": "AICPA & CIMA Alliance",
                "detail": "The AICPA and CIMA form an alliance to create the Chartered Global Management Accountant (CGMA) designation, uniting public and management accounting globally and expanding professional reach.",
                "significance": "Global professional accounting alliance",
                "location": "Global",
                "artifacts": "CGMA designation"
            },
            {
                "year": "2023",
                "title": "Generative AI Enters Accounting",
                "detail": "ChatGPT, Copilot, and other generative AI tools enter accounting workflows, enabling report drafting, complex reasoning, analysis, and natural language interaction with financial data.",
                "significance": "AI revolution in accounting begins",
                "location": "Global",
                "artifacts": "AI accounting tools"
            },
            {
                "year": "2025-26",
                "title": "Agentic AI Era Begins",
                "detail": "Agentic AI systems emerge, autonomously executing complete accounting workflows from document intake to review-ready outputs. Continuous auditing becomes reality with blockchain verification.",
                "significance": "Autonomous accounting systems",
                "location": "Global",
                "artifacts": "Agentic AI platforms"
            },
        ]
    },
]

CONTRIBUTORS = [
    {
        "name": "Kautilya (Chanakya)",
        "era": "Ancient",
        "contribution": "Arthashastra - comprehensive treasury, audit, and fraud prevention systems with 15 expenditure categories and secret agent verification",
        "year": "4th-2nd c. BCE",
        "location": "India",
        "field": "Government Accounting",
        "detail": "Advised paying accountants well to keep them moral - remarkably modern insight into internal controls",
    },
    {
        "name": "Benedetto Cotrugli",
        "era": "Renaissance",
        "contribution": "First written description of double-entry bookkeeping in 'Della mercatura e del mercante perfetto'",
        "year": "1458",
        "location": "Ragusa",
        "field": "Bookkeeping",
        "detail": "Described Venetian merchant practices that would form the basis of modern accounting",
    },
    {
        "name": "Luca Pacioli",
        "era": "Renaissance",
        "contribution": "Codified double-entry system; 'Father of Accounting'. Introduced accounting cycle, balance sheets, income statements, trial balances",
        "year": "1494",
        "location": "Venice",
        "field": "Bookkeeping",
        "detail": "Taught Leonardo da Vinci mathematics of perspective and proportionality",
    },
    {
        "name": "Josiah Wade",
        "era": "Early Modern",
        "contribution": "Established first professional auditing practice with Tribe Clarke & Co",
        "year": "1780",
        "location": "UK",
        "field": "Auditing",
        "detail": "Specialized in auditing merchant accounts during the rise of British commerce",
    },
    {
        "name": "Robert H. Montgomery",
        "era": "20th Century",
        "contribution": "Auditing Theory and Practice (1912); profession unification through 1936 merger",
        "year": "1912",
        "location": "USA",
        "field": "Auditing",
        "detail": "Founded Lybrand, Ross Bros. & Montgomery (1898), unified profession through AIA-ASCPA merger",
    },
    {
        "name": "William A. Paton",
        "era": "20th Century",
        "contribution": "Founded AAA (1916); The Accounting Review (1926); economic approach to accounting; 'Educator of the Century' (1987)",
        "year": "1916",
        "location": "USA",
        "field": "Accounting Theory",
        "detail": "Argued economic factors (inflation, interest rates) must inform financial statements",
    },
    {
        "name": "Carman G. Blough",
        "era": "20th Century",
        "contribution": "SEC ASR No. 4 (1938); foundation of modern GAAP; first SEC Chief Accountant",
        "year": "1935",
        "location": "USA",
        "field": "Standard Setting",
        "detail": "Declared statements without 'substantial authoritative support' are presumed misleading",
    },
    {
        "name": "George O. May",
        "era": "20th Century",
        "contribution": "Corporate audit principles; Price Waterhouse senior partner; 'Audits of Corporate Accounts' (1934)",
        "year": "1934",
        "location": "USA",
        "field": "Auditing",
        "detail": "Helped produce principles for NYSE-listed companies with Price Waterhouse",
    },
    {
        "name": "A.C. Littleton",
        "era": "20th Century",
        "contribution": "Paton & Littleton monograph (1940); historical cost theory; conceptual framework",
        "year": "1940",
        "location": "USA",
        "field": "Accounting Theory",
        "detail": "Established the conceptual framework for modern financial reporting standards",
    },
    {
        "name": "Robert Anthony",
        "era": "20th Century",
        "contribution": "First management accounting textbook (1956); cost accounting pioneer",
        "year": "1956",
        "location": "USA",
        "field": "Management Accounting",
        "detail": "Bridged the gap between financial and managerial accounting",
    },
    {
        "name": "Dennis Beresford",
        "era": "Modern",
        "contribution": "FASB Chairman (1987-1997); international accounting standardization advocate",
        "year": "1987",
        "location": "USA",
        "field": "Standard Setting",
        "detail": "Led FASB during a period of significant standard development and internationalization",
    },
    {
        "name": "Gerhard Mueller",
        "era": "Modern",
        "contribution": "Father of International Accounting Education; cross-border accounting research",
        "year": "1960s",
        "location": "USA",
        "field": "International Accounting",
        "detail": "Pioneered the study of accounting across different national systems",
    },
    {
        "name": "Barry Melancon",
        "era": "Modern",
        "contribution": "AICPA President/CEO since 1995; CGMA designation; profession transformation leader",
        "year": "1995-present",
        "location": "USA",
        "field": "Professional Leadership",
        "detail": "Guided AICPA through digital transformation and global alliance formation",
    },
    {
        "name": "Mary T. Washington Wylie",
        "era": "20th Century",
        "contribution": "First Black woman CPA in America (1943); opened doors for future generations",
        "year": "1943",
        "location": "USA",
        "field": "Trailblazer",
        "detail": "When no firm would hire her, she started her own practice and hired Black CPAs shut out from other firms",
    },
    {
        "name": "Larzette Hale-Wilson",
        "era": "20th Century",
        "contribution": "First Black woman PhD in Accounting (1955); head of School of Accountancy at Utah State",
        "year": "1955",
        "location": "USA",
        "field": "Trailblazer",
        "detail": "Despite facing racism during her CPA exam, she aced it and became an academic leader",
    },
]

FUTURE_TRENDS = [
    {
        "title": "Agentic AI & Autonomous Accounting",
        "description": "AI agents will autonomously execute complete accounting workflows from document intake to review-ready outputs. Systems will self-correct, learn from patterns, handle exceptions, and initiate account reconciliations without human intervention. However, 40% of agentic AI projects are expected to fail by 2027 due to poor change management.",
        "timeline": "2025-2028",
        "impact": "Revolutionary",
        "readiness": "Emerging",
        "color": "#FF6B6B",
        "progress": 25,
    },
    {
        "title": "Continuous Auditing & Real-Time Assurance",
        "description": "Blockchain and AI enable continuous auditing where transactions are verified instantaneously rather than annually. Annual audits become continuous monitoring, dramatically improving fraud detection, transparency, and investor confidence. Smart contracts automatically enforce compliance.",
        "timeline": "2026-2030",
        "impact": "High",
        "readiness": "Developing",
        "color": "#4ECDC4",
        "progress": 40,
    },
    {
        "title": "Quantum-Resistant Security",
        "description": "Quantum computing threatens current encryption methods. Post-quantum cryptography and Quantum Key Distribution (QKD) will protect financial data against future quantum attacks. Financial institutions must begin migration to quantum-safe algorithms by 2028.",
        "timeline": "2028-2035",
        "impact": "Critical",
        "readiness": "Research Phase",
        "color": "#45B7D1",
        "progress": 15,
    },
    {
        "title": "ESG & Sustainability Accounting",
        "description": "Environmental, Social, and Governance reporting becomes mandatory worldwide. Carbon accounting, social impact measurement, and integrated reporting merge with traditional financial statements. EU CSRD, IFRS S1/S2, and California SB 253/261 drive compliance. 70% of investors believe strong ESG performers deliver higher returns.",
        "timeline": "2025-2030",
        "impact": "High",
        "readiness": "Accelerating",
        "color": "#96CEB4",
        "progress": 60,
    },
    {
        "title": "The Accountant as Strategic Advisor",
        "description": "Automation handles compliance, freeing accountants for scenario analysis, business strategy, and value creation. New roles emerge: AI Accounting Analyst, AI Financial Reporting Specialist, AI Risk & Controls Specialist. Advisory services now account for 31% of firm revenue among growth-oriented firms.",
        "timeline": "2025-2030",
        "impact": "Transformative",
        "readiness": "Underway",
        "color": "#FFEAA7",
        "progress": 55,
    },
    {
        "title": "Global Standard Convergence",
        "description": "While full GAAP-IFRS convergence remains unlikely, greater harmonization through targeted convergence projects will reduce complexity for multinational companies. The SEC allows foreign companies to use IFRS, and most S&P 500 companies now incorporate some IFRS measures.",
        "timeline": "2026-2035",
        "impact": "Moderate",
        "readiness": "Ongoing",
        "color": "#DDA0DD",
        "progress": 45,
    },
]

STATISTICS = {
    "ai_adoption": {"daily_use": 46, "productivity_increase": 81, "investment_in_big_data": 97.2},
    "workforce": {"cpas_retiring_10yr": 75, "advisory_revenue_growth": 31, "expect_advisory_growth": 79},
    "esg": {"investor_interest": 57, "esg_return_belief": 70, "california_companies_affected": 15000},
}

GAAP_VS_IFRS = [
    {
        "aspect": "Development Costs",
        "gaap": "Expensed immediately as incurred",
        "ifrs": "Capitalized when technical and commercial feasibility criteria are met",
        "significance": "Major difference in R&D accounting",
    },
    {
        "aspect": "Asset Revaluation",
        "gaap": "Prohibited - assets held at historical cost",
        "ifrs": "Permitted - assets can be revalued to fair value",
        "significance": "Different balance sheet values",
    },
    {
        "aspect": "LIFO Inventory",
        "gaap": "Permitted as a cost flow assumption",
        "ifrs": "Prohibited - only FIFO or weighted average allowed",
        "significance": "Affects cost of goods sold and tax",
    },
    {
        "aspect": "Liability Classification",
        "gaap": "Distinguishes current vs. non-current liabilities",
        "ifrs": "No strict current/non-current distinction required",
        "significance": "Different balance sheet presentation",
    },
    {
        "aspect": "Revenue Recognition",
        "gaap": "Industry-specific guidance (ASC 606)",
        "ifrs": "Principles-based (IFRS 15)",
        "significance": "Different timing of revenue recognition",
    },
    {
        "aspect": "Impairment Testing",
        "gaap": "Two-step test for goodwill",
        "ifrs": "One-step test with stricter criteria",
        "significance": "Different impairment losses",
    },
]

ANCIENT_VS_MODERN = [
    {
        "aspect": "Recording Medium",
        "ancient": "Clay tokens, papyrus, bone labels",
        "modern": "Digital ledgers, cloud databases, blockchain",
        "evolution": "From physical to virtual records",
    },
    {
        "aspect": "Verification",
        "ancient": "Oral reporting, physical inspection, secret agents",
        "modern": "Independent audits, continuous monitoring, AI verification",
        "evolution": "From human to automated verification",
    },
    {
        "aspect": "Scope",
        "ancient": "Tax collection, royal inventory, public works",
        "modern": "Global financial reporting, ESG, sustainability, real-time analytics",
        "evolution": "From narrow to comprehensive reporting",
    },
    {
        "aspect": "Speed",
        "ancient": "Annual or biennial reporting cycles",
        "modern": "Real-time, continuous reporting and analysis",
        "evolution": "From periodic to continuous",
    },
    {
        "aspect": "Stakeholders",
        "ancient": "Kings, priests, tax collectors",
        "modern": "Investors, regulators, employees, communities, environment",
        "evolution": "From elite to universal accountability",
    },
]

QUOTES = [
    {
        "text": "Accounting and writing evolved side by side, with the need to record economic transactions driving the invention of written language itself.",
        "author": "Accounting Historians",
        "era": "Ancient",
    },
    {
        "text": "The end of all bookkeeping is to find out the true state of a man's affairs, and to know whether he be a gainer or loser.",
        "author": "Luca Pacioli",
        "era": "Renaissance",
    },
    {
        "text": "A good accountant must be a man of high moral standing, for he is the guardian of the financial integrity of the business.",
        "author": "Robert H. Montgomery",
        "era": "20th Century",
    },
    {
        "text": "The accountant of the future will be a strategic advisor, not just a number cruncher. Technology handles compliance; humans create value.",
        "author": "Modern Accounting Vision",
        "era": "Digital Age",
    },
    {
        "text": "Sound financial oversight is the backbone of any prosperous civilization.",
        "author": "Kautilya's Legacy",
        "era": "Ancient Wisdom",
    },
]

FUN_FACTS = [
    "The word 'audit' comes from Latin 'audire' (to hear) because medieval auditors literally listened to oral financial reports.",
    "Luca Pacioli taught Leonardo da Vinci mathematics - da Vinci illustrated Pacioli's book on divine proportions.",
    "Ancient Egyptian auditors could impose death penalties for accounting irregularities.",
    "Kautilya advised paying accountants well to keep them moral - a 2,300-year-old insight into internal controls.",
    "The first computer used for business was an IBM vacuum-tube machine in 1952.",
    "Mary T. Washington Wylie became the first Black woman CPA in 1943 by starting her own firm when no one would hire her.",
    "75% of current CPAs are expected to retire in the next 10 years, creating both a crisis and an opportunity.",
    "97.2% of companies now invest in big data analytics for accounting purposes.",
    "The Roman Empire's 'Res Gestae' was essentially the world's first annual report.",
    "Korean scholars developed a four-element bookkeeping system in the 11th century - 400 years before Pacioli.",
]

MGMT_ACCT_EVOLUTION = [
    {
        "stage": "Pre-1950",
        "focus": "Cost Determination & Financial Control",
        "methods": "Standard costing, budgetary control",
        "drivers": "Industrial Revolution, mass production",
    },
    {
        "stage": "By 1965",
        "focus": "Information for Planning & Control",
        "methods": "Decision analysis, responsibility accounting",
        "drivers": "Growth of conglomerates, decentralization",
    },
    {
        "stage": "By 1985",
        "focus": "Waste Reduction & Process Analysis",
        "methods": "Activity-based costing, total quality management",
        "drivers": "Japanese competition, quality movement",
    },
    {
        "stage": "By 1995",
        "focus": "Value Creation & Resource Optimization",
        "methods": "Balanced scorecard, strategic cost management",
        "drivers": "Globalization, shareholder value focus",
    },
    {
        "stage": "2020+",
        "focus": "AI-Driven Predictive Analytics",
        "methods": "Machine learning forecasting, real-time dashboards",
        "drivers": "Digital transformation, big data, AI",
    },
]

# ============================================================
# SESSION STATE
# ============================================================

if "current_page" not in st.session_state:
    st.session_state.current_page = "🏠 Home"
if "selected_era" not in st.session_state:
    st.session_state.selected_era = None

def set_page(page):
    st.session_state.current_page = page
    st.session_state.selected_era = None
    st.rerun()

def get_era_by_id(era_id):
    for era in ERAS:
        if era["id"] == era_id:
            return era
    return None

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <div style="font-size: 3rem;">📊</div>
        <div style="font-family: Cinzel, serif; font-size: 1.3rem; color: #4ECDC4; font-weight: 700;">Accounting</div>
        <div style="font-family: Inter, sans-serif; font-size: 0.75rem; color: #8888aa; letter-spacing: 2px;">THROUGH THE AGES</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.1);'>", unsafe_allow_html=True)

    pages = [
        "🏠 Home",
        "📅 Interactive Timeline",
        "👥 Key Contributors",
        "🔮 Future of Accounting",
        "📊 Statistics & Insights",
        "⚖️ GAAP vs IFRS",
        "🏛️ Ancient vs Modern",
        "📈 Management Accounting Evolution",
        "💡 Fun Facts & Quotes",
        "🔍 Search & Explore"
    ]

    for page in pages:
        if st.button(page, key=f"nav_{page}", use_container_width=True):
            set_page(page)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.1);'>", unsafe_allow_html=True)

    st.markdown("<div style='font-family: Cinzel; font-size: 0.9rem; color: #8888aa; margin-bottom: 10px;'>QUICK JUMP TO ERA</div>", unsafe_allow_html=True)

    for era in ERAS:
        if st.button(f"{era['icon']} {era['period']}", key=f"era_{era['id']}", use_container_width=True):
            st.session_state.current_page = "📅 Interactive Timeline"
            st.session_state.selected_era = era["id"]
            st.rerun()

    st.markdown("""
    <div style="margin-top: 40px; font-size: 0.75rem; color: #555577; text-align: center;">
        <div>📊 Accounting Through the Ages</div>
        <div>9,500+ Years of Financial History</div>
        <div style="margin-top: 10px;">Built with Streamlit</div>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# HOME PAGE
# ============================================================

if st.session_state.current_page == "🏠 Home":
    st.markdown("""
    <div style="text-align: center; padding: 40px 0 20px 0;">
        <div class="main-title">Accounting Through the Ages</div>
        <div class="subtitle">A Journey Through 9,500 Years of Financial History</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #FF6B6B;">9,500+</div>
            <div class="stat-label">Years of History</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #4ECDC4;">37</div>
            <div class="stat-label">Historic Events</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #45B7D1;">15</div>
            <div class="stat-label">Key Contributors</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #FFEAA7;">8</div>
            <div class="stat-label">Historical Eras</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    featured_quote = QUOTES[3]
    st.markdown(f"""
    <div class="quote-block">
        "{featured_quote['text']}"
        <div class="quote-author">— {featured_quote['author']} ({featured_quote['era']})</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-header">Explore the Eras</div>', unsafe_allow_html=True)

    cols = st.columns(2)
    for i, era in enumerate(ERAS):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="era-card" style="--era-color: {era['color']};">
                <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 10px;">
                    <div style="font-size: 2.5rem;">{era['icon']}</div>
                    <div>
                        <div class="era-title">{era['title']}</div>
                        <div class="era-period">{era['period']}</div>
                    </div>
                </div>
                <div class="era-description">{era['description']}</div>
                <div style="margin-top: 15px; display: flex; gap: 10px; flex-wrap: wrap;">
                    <span class="badge" style="background: {era['color']}20; color: {era['color']}; border: 1px solid {era['color']}40;">
                        {len(era['events'])} Events
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"Explore {era['title']} →", key=f"explore_{era['id']}"):
                st.session_state.current_page = "📅 Interactive Timeline"
                st.session_state.selected_era = era["id"]
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-header">Quick Access</div>', unsafe_allow_html=True)

    quick_cols = st.columns(3)
    quick_sections = [
        ("👥 Key Contributors", "Meet the pioneers who shaped accounting", "#4ECDC4"),
        ("🔮 Future of Accounting", "Discover tomorrow's accounting landscape", "#45B7D1"),
        ("📊 Statistics & Insights", "Data-driven view of the profession", "#FFEAA7"),
        ("⚖️ GAAP vs IFRS", "Compare global accounting standards", "#DDA0DD"),
        ("💡 Fun Facts", "Surprising stories from accounting history", "#FDCB6E"),
        ("🔍 Search & Explore", "Find specific topics and information", "#E17055"),
    ]

    for i, (title, desc, color) in enumerate(quick_sections):
        with quick_cols[i % 3]:
            st.markdown(f"""
            <div style="background: linear-gradient(145deg, rgba(255,255,255,0.03) 0%, rgba(255,255,255,0.01) 100%); 
                        border: 1px solid rgba(255,255,255,0.08); border-radius: 15px; padding: 20px; margin: 10px 0;">
                <div style="font-family: Playfair Display, serif; font-size: 1.1rem; color: {color}; font-weight: 700;">{title}</div>
                <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa; margin-top: 5px;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"Go →", key=f"quick_{i}"):
                st.session_state.current_page = title
                st.rerun()

# ============================================================
# INTERACTIVE TIMELINE PAGE
# ============================================================

elif st.session_state.current_page == "📅 Interactive Timeline":
    st.markdown('<div class="section-header">📅 Interactive Timeline</div>', unsafe_allow_html=True)

    era_options = ["All Eras"] + [f"{era['icon']} {era['title']}" for era in ERAS]

    if st.session_state.selected_era:
        default_idx = next((i+1 for i, e in enumerate(ERAS) if e["id"] == st.session_state.selected_era), 0)
    else:
        default_idx = 0

    selected = st.selectbox("Select Era to Explore:", era_options, index=default_idx)

    if selected != "All Eras":
        selected_era = None
        for era in ERAS:
            if era["title"] in selected:
                selected_era = era
                break
    else:
        selected_era = None

    if selected_era:
        era = selected_era
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, {era['color']}20 0%, {era.get('bg_color', 'rgba(0,0,0,0.2)')} 100%); 
                    border-radius: 20px; padding: 30px; margin: 20px 0; border: 1px solid {era['color']}40;">
            <div style="display: flex; align-items: center; gap: 20px; margin-bottom: 20px;">
                <div style="font-size: 4rem;">{era['icon']}</div>
                <div>
                    <div style="font-family: Cinzel, serif; font-size: 2rem; color: {era['color']}; font-weight: 700;">
                        {era['title']}
                    </div>
                    <div style="font-family: Inter, sans-serif; font-size: 1rem; color: #8888aa; letter-spacing: 2px; text-transform: uppercase;">
                        {era['period']}
                    </div>
                </div>
            </div>
            <div style="font-family: Inter, sans-serif; font-size: 1.1rem; color: #b0b0d0; line-height: 1.8;">
                {era['description']}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        for i, event in enumerate(era["events"]):
            st.markdown(f"""
            <div class="event-card" style="--event-color: {era['color']};">
                <div class="event-year">{event['year']}</div>
                <div class="event-title">{event['title']}</div>
                <div class="event-detail">{event['detail']}</div>
                <div style="margin-top: 10px; display: flex; gap: 10px; flex-wrap: wrap;">
                    <span class="badge" style="background: {era['color']}15; color: {era['color']}; border: 1px solid {era['color']}30;">
                        📍 {event['location']}
                    </span>
                    <span class="badge" style="background: {era['color']}15; color: {era['color']}; border: 1px solid {era['color']}30;">
                        🏛️ {event['artifacts']}
                    </span>
                </div>
                <div class="event-significance">⭐ {event['significance']}</div>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div style="font-family: Inter, sans-serif; color: #8888aa; text-align: center; margin-bottom: 30px;">
            Scroll through 9,500 years of accounting history. Select an era above for detailed exploration.
        </div>
        """, unsafe_allow_html=True)

        for era in ERAS:
            with st.expander(f"{era['icon']} {era['title']} ({era['period']})"):
                st.markdown(f"""
                <div style="color: #b0b0d0; font-family: Inter, sans-serif; margin-bottom: 15px;">
                    {era['description']}
                </div>
                """, unsafe_allow_html=True)

                for event in era["events"]:
                    st.markdown(f"""
                    <div style="border-left: 3px solid {era['color']}; padding-left: 15px; margin: 10px 0;">
                        <div style="color: {era['color']}; font-weight: 700; font-family: Cinzel, serif;">{event['year']}</div>
                        <div style="color: #ffffff; font-weight: 600;">{event['title']}</div>
                        <div style="color: #8888aa; font-size: 0.85rem;">{event['significance']}</div>
                    </div>
                    """, unsafe_allow_html=True)

                if st.button(f"View Full Details →", key=f"detail_{era['id']}"):
                    st.session_state.selected_era = era["id"]
                    st.rerun()

# ============================================================
# CONTRIBUTORS PAGE
# ============================================================

elif st.session_state.current_page == "👥 Key Contributors":
    st.markdown('<div class="section-header">👥 Key Contributors to Accounting</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; color: #8888aa; font-family: Inter, sans-serif; margin-bottom: 30px;">
        The visionaries, scholars, and practitioners who shaped the accounting profession across millennia.
    </div>
    """, unsafe_allow_html=True)

    eras_list = ["All"] + list(set(c["era"] for c in CONTRIBUTORS))
    selected_era_filter = st.selectbox("Filter by Era:", eras_list)

    fields_list = ["All"] + list(set(c["field"] for c in CONTRIBUTORS))
    selected_field_filter = st.selectbox("Filter by Field:", fields_list)

    filtered_contributors = CONTRIBUTORS
    if selected_era_filter != "All":
        filtered_contributors = [c for c in filtered_contributors if c["era"] == selected_era_filter]
    if selected_field_filter != "All":
        filtered_contributors = [c for c in filtered_contributors if c["field"] == selected_field_filter]

    st.markdown(f"<div style='color: #8888aa; margin: 20px 0;'>Showing {len(filtered_contributors)} contributors</div>", unsafe_allow_html=True)

    cols = st.columns(3)
    for i, contributor in enumerate(filtered_contributors):
        with cols[i % 3]:
            era_colors = {"Ancient": "#FF6B6B", "Renaissance": "#4ECDC4", "Early Modern": "#45B7D1", "20th Century": "#96CEB4", "Modern": "#FFEAA7"}
            color = era_colors.get(contributor["era"], "#DDA0DD")
            st.markdown(f"""
            <div class="contributor-card" style="border-top: 3px solid {color};">
                <div class="contributor-name">{contributor['name']}</div>
                <div style="display: flex; gap: 8px; margin-top: 5px; flex-wrap: wrap;">
                    <span class="badge" style="background: {color}20; color: {color}; border: 1px solid {color}40;">{contributor['era']}</span>
                    <span class="badge" style="background: rgba(255,255,255,0.05); color: #8888aa; border: 1px solid rgba(255,255,255,0.1);">{contributor['field']}</span>
                </div>
                <div style="margin-top: 8px; font-size: 0.8rem; color: #777799;">
                    📅 {contributor['year']} | 📍 {contributor['location']}
                </div>
                <div class="contributor-contribution">{contributor['contribution']}</div>
                <div style="margin-top: 10px; padding: 10px; background: rgba(255,255,255,0.03); border-radius: 8px; font-size: 0.8rem; color: #9999bb; font-style: italic;">
                    {contributor['detail']}
                </div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# FUTURE OF ACCOUNTING PAGE
# ============================================================

elif st.session_state.current_page == "🔮 Future of Accounting":
    st.markdown('<div class="section-header">🔮 The Future of Accounting</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; color: #8888aa; font-family: Inter, sans-serif; margin-bottom: 30px; max-width: 800px; margin-left: auto; margin-right: auto;">
        From agentic AI to quantum-resistant security, discover the forces reshaping the accounting profession in the coming decade.
    </div>
    """, unsafe_allow_html=True)

    for trend in FUTURE_TRENDS:
        impact_class = "badge-revolutionary" if trend["impact"] == "Revolutionary" else ("badge-high" if trend["impact"] == "High" else "badge-moderate")
        st.markdown(f"""
        <div class="trend-card">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 15px;">
                <div class="trend-title">{trend['title']}</div>
                <div style="display: flex; gap: 8px;">
                    <span class="badge {impact_class}">{trend['impact']} Impact</span>
                    <span class="badge" style="background: rgba(69,183,209,0.2); color: #45B7D1; border: 1px solid rgba(69,183,209,0.3);">{trend['readiness']}</span>
                </div>
            </div>
            <div class="trend-timeline">⏱️ Timeline: {trend['timeline']}</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.95rem; color: #b0b0d0; line-height: 1.7; margin-top: 15px;">
                {trend['description']}
            </div>
            <div style="margin-top: 15px;">
                <div style="display: flex; justify-content: space-between; font-size: 0.8rem; color: #8888aa; margin-bottom: 5px;">
                    <span>Readiness Level</span>
                    <span>{trend['progress']}%</span>
                </div>
                <div class="progress-container">
                    <div class="progress-bar" style="width: {trend['progress']}%; background: linear-gradient(90deg, {trend['color']}, {trend['color']}80);"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-header" style="font-size: 1.8rem;">Skills for the Future Accountant</div>', unsafe_allow_html=True)

    skills = [
        ("Python & Data Analytics", "Essential for processing large datasets and building financial models", 85, "#FF6B6B"),
        ("AI Prompt Engineering", "Ability to effectively communicate with and guide AI systems", 70, "#4ECDC4"),
        ("Cybersecurity Fluency", "Understanding quantum threats and data protection strategies", 65, "#45B7D1"),
        ("ESG & Sustainability Expertise", "Carbon accounting, social impact measurement, integrated reporting", 75, "#96CEB4"),
        ("Strategic Advisory", "Business strategy, scenario analysis, value creation consulting", 80, "#FFEAA7"),
        ("Blockchain Understanding", "Smart contracts, decentralized ledgers, continuous auditing", 55, "#DDA0DD"),
    ]

    cols = st.columns(2)
    for i, (skill, desc, level, color) in enumerate(skills):
        with cols[i % 2]:
            st.markdown(f"""
            <div style="background: linear-gradient(145deg, rgba(255,255,255,0.03) 0%, rgba(255,255,255,0.01) 100%); 
                        border: 1px solid rgba(255,255,255,0.08); border-radius: 15px; padding: 20px; margin: 10px 0;">
                <div style="font-family: Playfair Display, serif; font-size: 1.1rem; color: {color}; font-weight: 700;">{skill}</div>
                <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa; margin: 8px 0;">{desc}</div>
                <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: #8888aa; margin-bottom: 5px;">
                    <span>Importance</span>
                    <span>{level}%</span>
                </div>
                <div class="progress-container">
                    <div class="progress-bar" style="width: {level}%; background: linear-gradient(90deg, {color}, {color}80);"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# STATISTICS PAGE
# ============================================================

elif st.session_state.current_page == "📊 Statistics & Insights":
    st.markdown('<div class="section-header">📊 Statistics & Insights</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; color: #8888aa; font-family: Inter, sans-serif; margin-bottom: 30px;">
        Data-driven insights into the current state and trajectory of the accounting profession.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family: Cinzel, serif; font-size: 1.5rem; color: #4ECDC4; margin: 30px 0 20px 0;">🤖 AI Adoption in Accounting</div>
    """, unsafe_allow_html=True)

    ai_stats = STATISTICS["ai_adoption"]
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #FF6B6B;">46%</div>
            <div class="stat-label">Use AI Daily in Their Work</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #4ECDC4;">81%</div>
            <div class="stat-label">Report Increased Productivity from AI</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #45B7D1;">97.2%</div>
            <div class="stat-label">Invest in Big Data Analytics</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family: Cinzel, serif; font-size: 1.5rem; color: #FFEAA7; margin: 40px 0 20px 0;">👔 Workforce Transformation</div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #FFEAA7;">75%</div>
            <div class="stat-label">CPAs Expected to Retire in Next 10 Years</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #DDA0DD;">31%</div>
            <div class="stat-label">Advisory Revenue Share (Growth Firms)</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #FDCB6E;">79%</div>
            <div class="stat-label">Expect Growth in Advisory Services</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family: Cinzel, serif; font-size: 1.5rem; color: #96CEB4; margin: 40px 0 20px 0;">🌱 ESG & Sustainability</div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #96CEB4;">57%</div>
            <div class="stat-label">Investors Show Increased ESG Interest</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #4ECDC4;">70%</div>
            <div class="stat-label">Believe Strong ESG = Higher Returns</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number" style="color: #45B7D1;">15,000</div>
            <div class="stat-label">Companies Affected by California SB 253/261</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family: Cinzel, serif; font-size: 1.5rem; color: #DDA0DD; margin: 40px 0 20px 0;">📈 Historical Milestones</div>
    """, unsafe_allow_html=True)

    milestones = [
        ("7500 BCE", "First accounting records (clay tokens)", "#FF6B6B"),
        ("1494", "Pacioli codifies double-entry", "#4ECDC4"),
        ("1896", "First CPA law passed", "#45B7D1"),
        ("1934", "SEC established", "#FFEAA7"),
        ("1973", "FASB created", "#DDA0DD"),
        ("2002", "Sarbanes-Oxley enacted", "#FDCB6E"),
        ("2023", "Generative AI enters accounting", "#E17055"),
    ]

    for i, (year, desc, color) in enumerate(milestones):
        is_left = i % 2 == 0
        align = "right" if is_left else "left"
        margin = "margin-right: 55%;" if is_left else "margin-left: 55%;"
        st.markdown(f"""
        <div style="{margin} text-align: {align}; padding: 15px; position: relative;">
            <div style="position: absolute; {"right: -25px;" if is_left else "left: -25px;"} top: 50%; transform: translateY(-50%); width: 15px; height: 15px; background: {color}; border-radius: 50%; border: 3px solid rgba(255,255,255,0.3); box-shadow: 0 0 10px {color};"></div>
            <div style="font-family: Cinzel, serif; font-size: 1.1rem; color: {color}; font-weight: 700;">{year}</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #b0b0d0;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# GAAP VS IFRS PAGE
# ============================================================

elif st.session_state.current_page == "⚖️ GAAP vs IFRS":
    st.markdown('<div class="section-header">⚖️ GAAP vs IFRS Comparison</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; color: #8888aa; font-family: Inter, sans-serif; margin-bottom: 30px; max-width: 800px; margin-left: auto; margin-right: auto;">
        The two dominant accounting frameworks shaping global financial reporting.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(145deg, rgba(255,107,107,0.1) 0%, rgba(255,107,107,0.05) 100%); 
                    border: 1px solid rgba(255,107,107,0.3); border-radius: 20px; padding: 25px; text-align: center;">
            <div style="font-family: Cinzel, serif; font-size: 2rem; color: #FF6B6B; font-weight: 700;">GAAP</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa; margin-top: 5px;">Generally Accepted Accounting Principles</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.8rem; color: #b0b0d0; margin-top: 15px; line-height: 1.6;">
                <strong>Used by:</strong> United States<br>
                <strong>Approach:</strong> Rules-based<br>
                <strong>Setter:</strong> FASB<br>
                <strong>Focus:</strong> Investor protection<br>
                <strong>Detail:</strong> Industry-specific guidance
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="background: linear-gradient(145deg, rgba(78,205,196,0.1) 0%, rgba(78,205,196,0.05) 100%); 
                    border: 1px solid rgba(78,205,196,0.3); border-radius: 20px; padding: 25px; text-align: center;">
            <div style="font-family: Cinzel, serif; font-size: 2rem; color: #4ECDC4; font-weight: 700;">IFRS</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa; margin-top: 5px;">International Financial Reporting Standards</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.8rem; color: #b0b0d0; margin-top: 15px; line-height: 1.6;">
                <strong>Used by:</strong> 140+ countries<br>
                <strong>Approach:</strong> Principles-based<br>
                <strong>Setter:</strong> IASB<br>
                <strong>Focus:</strong> Global comparability<br>
                <strong>Detail:</strong> Broad principles
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family: Cinzel, serif; font-size: 1.3rem; color: #ffffff; margin: 30px 0 20px 0;">Detailed Comparison</div>
    """, unsafe_allow_html=True)

    df_comparison = pd.DataFrame(GAAP_VS_IFRS)
    st.dataframe(df_comparison, use_container_width=True, hide_index=True)

    st.markdown("""
    <div style="font-family: Cinzel, serif; font-size: 1.3rem; color: #ffffff; margin: 30px 0 20px 0;">🔍 Deep Dive by Aspect</div>
    """, unsafe_allow_html=True)

    selected_aspect = st.selectbox("Select an accounting aspect to explore:", [item["aspect"] for item in GAAP_VS_IFRS])

    aspect_data = next(item for item in GAAP_VS_IFRS if item["aspect"] == selected_aspect)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(145deg, rgba(255,107,107,0.1) 0%, transparent 100%); 
                    border-left: 4px solid #FF6B6B; border-radius: 0 15px 15px 0; padding: 20px;">
            <div style="font-family: Cinzel, serif; font-size: 1.2rem; color: #FF6B6B; font-weight: 700;">GAAP Approach</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.95rem; color: #b0b0d0; margin-top: 10px; line-height: 1.6;">
                {aspect_data['gaap']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(145deg, rgba(78,205,196,0.1) 0%, transparent 100%); 
                    border-left: 4px solid #4ECDC4; border-radius: 0 15px 15px 0; padding: 20px;">
            <div style="font-family: Cinzel, serif; font-size: 1.2rem; color: #4ECDC4; font-weight: 700;">IFRS Approach</div>
            <div style="font-family: Inter, sans-serif; font-size: 0.95rem; color: #b0b0d0; margin-top: 10px; line-height: 1.6;">
                {aspect_data['ifrs']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background: linear-gradient(90deg, rgba(255,234,167,0.1) 0%, transparent 100%); 
                border-left: 4px solid #FFEAA7; border-radius: 0 15px 15px 0; padding: 15px; margin-top: 15px;">
        <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #FFEAA7; font-weight: 600;">💡 Why It Matters: {aspect_data['significance']}</div>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# ANCIENT VS MODERN PAGE
# ============================================================

elif st.session_state.current_page == "🏛️ Ancient vs Modern":
    st.markdown('<div class="section-header">🏛️ Ancient vs Modern Accounting</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; color: #8888aa; font-family: Inter, sans-serif; margin-bottom: 30px; max-width: 800px; margin-left: auto; margin-right: auto;">
        A fascinating comparison of how accounting practices have evolved from ancient civilizations to the digital age.
    </div>
    """, unsafe_allow_html=True)

    for item in ANCIENT_VS_MODERN:
        with st.expander(f"📊 {item['aspect']}"):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div style="background: linear-gradient(145deg, rgba(255,107,107,0.1) 0%, transparent 100%); 
                            border-radius: 15px; padding: 20px; height: 100%;">
                    <div style="font-family: Cinzel, serif; font-size: 1.1rem; color: #FF6B6B; font-weight: 700; margin-bottom: 10px;">
                        🏺 Ancient
                    </div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.95rem; color: #b0b0d0; line-height: 1.6;">
                        {item['ancient']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div style="background: linear-gradient(145deg, rgba(78,205,196,0.1) 0%, transparent 100%); 
                            border-radius: 15px; padding: 20px; height: 100%;">
                    <div style="font-family: Cinzel, serif; font-size: 1.1rem; color: #4ECDC4; font-weight: 700; margin-bottom: 10px;">
                        💻 Modern
                    </div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.95rem; color: #b0b0d0; line-height: 1.6;">
                        {item['modern']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"""
            <div style="text-align: center; margin-top: 15px; padding: 10px; background: rgba(255,255,255,0.03); border-radius: 10px;">
                <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #FFEAA7; font-weight: 600;">
                    🔄 Evolution: {item['evolution']}
                </div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# MANAGEMENT ACCOUNTING EVOLUTION PAGE
# ============================================================

elif st.session_state.current_page == "📈 Management Accounting Evolution":
    st.markdown('<div class="section-header">📈 Management Accounting Evolution</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; color: #8888aa; font-family: Inter, sans-serif; margin-bottom: 30px;">
        The five stages of management accounting evolution, from cost determination to AI-driven predictive analytics.
    </div>
    """, unsafe_allow_html=True)

    colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7"]

    for i, stage in enumerate(MGMT_ACCT_EVOLUTION):
        color = colors[i]
        st.markdown(f"""
        <div style="background: linear-gradient(145deg, {color}10 0%, rgba(0,0,0,0.2) 100%); 
                    border: 1px solid {color}30; border-radius: 20px; padding: 25px; margin: 20px 0;">
            <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 15px;">
                <div style="width: 50px; height: 50px; background: {color}; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-family: Cinzel, serif; font-size: 1.2rem; color: #0a0a1a; font-weight: 900;">
                    {i+1}
                </div>
                <div>
                    <div style="font-family: Playfair Display, serif; font-size: 1.3rem; color: {color}; font-weight: 700;">
                        {stage['stage']}
                    </div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa;">
                        Focus: {stage['focus']}
                    </div>
                </div>
            </div>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                <div style="background: rgba(255,255,255,0.03); border-radius: 10px; padding: 15px;">
                    <div style="font-family: Inter, sans-serif; font-size: 0.75rem; color: {color}; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px;">Methods</div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #b0b0d0; line-height: 1.5;">{stage['methods']}</div>
                </div>
                <div style="background: rgba(255,255,255,0.03); border-radius: 10px; padding: 15px;">
                    <div style="font-family: Inter, sans-serif; font-size: 0.75rem; color: {color}; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px;">Key Drivers</div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #b0b0d0; line-height: 1.5;">{stage['drivers']}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# FUN FACTS & QUOTES PAGE
# ============================================================

elif st.session_state.current_page == "💡 Fun Facts & Quotes":
    st.markdown('<div class="section-header">💡 Fun Facts & Quotes</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="font-family: Cinzel, serif; font-size: 1.5rem; color: #FFEAA7; margin-bottom: 20px;">🎯 Fun Facts</div>
        """, unsafe_allow_html=True)

        for i, fact in enumerate(FUN_FACTS):
            st.markdown(f"""
            <div style="background: linear-gradient(145deg, rgba(255,234,167,0.05) 0%, rgba(255,234,167,0.02) 100%); 
                        border: 1px solid rgba(255,234,167,0.15); border-radius: 15px; padding: 15px; margin: 10px 0;">
                <div style="display: flex; gap: 10px;">
                    <div style="font-size: 1.5rem; flex-shrink: 0;">💡</div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #d0d0e0; line-height: 1.6;">
                        {fact}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="font-family: Cinzel, serif; font-size: 1.5rem; color: #4ECDC4; margin-bottom: 20px;">💬 Quotes</div>
        """, unsafe_allow_html=True)

        for quote in QUOTES:
            st.markdown(f"""
            <div class="quote-block" style="margin: 15px 0;">
                "{quote['text']}"
                <div class="quote-author">— {quote['author']} <span style="color: #8888aa;">({quote['era']})</span></div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# SEARCH & EXPLORE PAGE
# ============================================================

elif st.session_state.current_page == "🔍 Search & Explore":
    st.markdown('<div class="section-header">🔍 Search & Explore</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; color: #8888aa; font-family: Inter, sans-serif; margin-bottom: 30px;">
        Search across all eras, events, contributors, and topics in the history of accounting.
    </div>
    """, unsafe_allow_html=True)

    search_query = st.text_input("🔍 Search for topics, people, years, or concepts:", placeholder="e.g., Pacioli, double-entry, SEC, AI, Kautilya...")

    if search_query:
        search_lower = search_query.lower()
        results = []

        for era in ERAS:
            for event in era["events"]:
                searchable_text = f"{event['title']} {event['detail']} {event['year']} {event['location']} {event['artifacts']}"
                if search_lower in searchable_text.lower():
                    results.append({"type": "event", "era": era, "data": event})

        for contributor in CONTRIBUTORS:
            searchable_text = f"{contributor['name']} {contributor['contribution']} {contributor['field']} {contributor['era']}"
            if search_lower in searchable_text.lower():
                results.append({"type": "contributor", "data": contributor})

        for trend in FUTURE_TRENDS:
            if search_lower in f"{trend['title']} {trend['description']}".lower():
                results.append({"type": "trend", "data": trend})

        st.markdown(f"<div style='color: #4ECDC4; font-family: Inter; margin: 20px 0;'>Found {len(results)} results for '{search_query}'</div>", unsafe_allow_html=True)

        if not results:
            st.markdown("""
            <div style="text-align: center; padding: 40px; color: #8888aa;">
                <div style="font-size: 3rem;">🔍</div>
                <div style="margin-top: 10px;">No results found. Try searching for:</div>
                <div style="margin-top: 10px; font-size: 0.85rem;">
                    Pacioli, double-entry, SEC, FASB, Kautilya, audit, GAAP, IFRS, AI, blockchain, Enron, Montgomery, Paton...
                </div>
            </div>
            """, unsafe_allow_html=True)

        for result in results:
            if result["type"] == "event":
                era = result["era"]
                event = result["data"]
                st.markdown(f"""
                <div style="background: linear-gradient(145deg, {era['color']}10 0%, rgba(0,0,0,0.2) 100%); 
                            border-left: 4px solid {era['color']}; border-radius: 0 15px 15px 0; padding: 20px; margin: 10px 0;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <span style="color: {era['color']}; font-family: Cinzel, serif; font-weight: 700;">{event['year']}</span>
                            <span style="color: #8888aa; margin-left: 10px;">| {era['title']}</span>
                        </div>
                        <span class="badge" style="background: {era['color']}20; color: {era['color']}; border: 1px solid {era['color']}40;">Event</span>
                    </div>
                    <div style="font-family: Playfair Display, serif; font-size: 1.2rem; color: #ffffff; margin: 8px 0;">{event['title']}</div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #b0b0d0; line-height: 1.5;">{event['detail'][:200]}...</div>
                </div>
                """, unsafe_allow_html=True)

            elif result["type"] == "contributor":
                c = result["data"]
                era_colors = {"Ancient": "#FF6B6B", "Renaissance": "#4ECDC4", "Early Modern": "#45B7D1", "20th Century": "#96CEB4", "Modern": "#FFEAA7"}
                color = era_colors.get(c["era"], "#DDA0DD")
                st.markdown(f"""
                <div style="background: linear-gradient(145deg, {color}10 0%, rgba(0,0,0,0.2) 100%); 
                            border-left: 4px solid {color}; border-radius: 0 15px 15px 0; padding: 20px; margin: 10px 0;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div style="font-family: Playfair Display, serif; font-size: 1.2rem; color: #ffffff; font-weight: 700;">{c['name']}</div>
                        <span class="badge" style="background: {color}20; color: {color}; border: 1px solid {color}40;">Contributor</span>
                    </div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa; margin: 5px 0;">{c['era']} | {c['field']} | {c['year']}</div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #b0b0d0; line-height: 1.5;">{c['contribution']}</div>
                </div>
                """, unsafe_allow_html=True)

            elif result["type"] == "trend":
                t = result["data"]
                st.markdown(f"""
                <div style="background: linear-gradient(145deg, rgba(78,205,196,0.1) 0%, rgba(0,0,0,0.2) 100%); 
                            border-left: 4px solid #4ECDC4; border-radius: 0 15px 15px 0; padding: 20px; margin: 10px 0;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div style="font-family: Playfair Display, serif; font-size: 1.2rem; color: #4ECDC4; font-weight: 700;">{t['title']}</div>
                        <span class="badge" style="background: rgba(78,205,196,0.2); color: #4ECDC4; border: 1px solid rgba(78,205,196,0.3);">Future Trend</span>
                    </div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #8888aa; margin: 5px 0;">Timeline: {t['timeline']} | Impact: {t['impact']}</div>
                    <div style="font-family: Inter, sans-serif; font-size: 0.9rem; color: #b0b0d0; line-height: 1.5;">{t['description'][:200]}...</div>
                </div>
                """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div style="text-align: center; margin-top: 40px;">
            <div style="font-family: Cinzel, serif; font-size: 1.2rem; color: #8888aa; margin-bottom: 20px;">Popular Searches</div>
        </div>
        """, unsafe_allow_html=True)

        popular = ["Pacioli", "Double-entry", "SEC", "FASB", "Kautilya", "Audit", "GAAP", "IFRS", "AI", "Blockchain", "Enron", "Sarbanes-Oxley", "Montgomery", "Paton", "Blough"]
        pop_cols = st.columns(5)
        for i, term in enumerate(popular):
            with pop_cols[i % 5]:
                if st.button(f"🔍 {term}", key=f"pop_{term}"):
                    st.session_state.search_query = term
                    st.rerun()

# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="app-footer">
    <div style="font-family: Cinzel, serif; font-size: 1.1rem; color: #4ECDC4; margin-bottom: 10px;">
        📊 Accounting Through the Ages
    </div>
    <div style="font-family: Inter, sans-serif; font-size: 0.85rem; color: #666688; line-height: 1.8;">
        A comprehensive exploration of 9,500+ years of accounting history<br>
        From ancient Mesopotamian clay tokens to AI-driven autonomous accounting systems<br>
        <div style="margin-top: 15px; font-size: 0.75rem; color: #555577;">
            Built with Streamlit | Data compiled from historical records, academic sources, and industry reports
        </div>
    </div>
</div>
""", unsafe_allow_html=True)