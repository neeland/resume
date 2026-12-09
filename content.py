"""Resume content for the ATS (single-column, parser-safe) build.

Plain text only here; build_ats.py applies the styling. Update a detail and
rebuild with `python build_ats.py`. The designed HTML resume keeps its own wording.

NOTE: set LINKEDIN to your real profile handle before sending.
"""

from __future__ import annotations

NAME = "Neelan Pather"
TITLE = "Data Science Manager  |  Qualified Actuary (Generative AI & Financial Services)"
LOCATION = "Johannesburg, South Africa"
PHONE = "+27 82 796 2719"
EMAIL = "neelan.pather@gmail.com"
GITHUB = "github.com/neeland"
LINKEDIN = "linkedin.com/in/neelan-pather"  # <-- TODO: confirm/replace handle
NATIONALITY = "South African"

SUMMARY = (
    "Data Science Manager and qualified actuary (Fellow of the Institute and "
    "Faculty of Actuaries, FIA; Chartered Enterprise Risk Actuary, CERA) with "
    "14+ years in financial services. Specialises in Generative AI (Gen AI), "
    "applied machine learning, and financial risk modelling, leading delivery "
    "of production AI applications at scale across complex legacy insurance "
    "environments. Pairs technical depth in Python with a pragmatic grasp of "
    "the organisational change AI adoption requires. Currently driving "
    "Generative AI sales and servicing applications in short-term insurance."
)

SKILLS = [
    ("Programming & Data", "Python, R, Java, Visual Basic for Applications (VBA), Excel"),
    (
        "Machine Learning & Generative AI",
        "Applied Machine Learning, Generative AI (Gen AI), Large Language Model "
        "(LLM) applications, Automatic Speech Recognition (ASR), Predictive "
        "Maintenance / Digital Twin modelling",
    ),
    (
        "Actuarial & Financial Risk",
        "Financial Risk Modelling, Actuarial Valuation, Prophet, Enterprise Risk "
        "Management, Market-Risk Hedging, Pricing",
    ),
    (
        "Leadership & Delivery",
        "Technical Leadership, Data Science Team Management, Strategic Planning, "
        "Actuarial Consulting, Stakeholder Engagement",
    ),
]

EXPERIENCE = [
    {
        "title": "Data Science Manager",
        "org": "Old Mutual Insure, Johannesburg",
        "dates": "Oct 2024 – Present",
        "focus": "Generative AI Sales & Servicing Applications Manager",
        "bullets": [
            "Lead delivery of Generative AI (Gen AI) applications at scale across "
            "a complex legacy short-term insurance environment.",
            "Built end-to-end quote automation for Personal and Commercial Lines.",
            "Delivered a bulk book take-on workflow to streamline large-scale "
            "policy onboarding.",
            "Produced market pricing insights to inform underwriting and pricing "
            "decisions.",
        ],
    },
    {
        "title": "Data Science Manager (Consulting)",
        "org": "Analytix Engine, Johannesburg",
        "dates": "Nov 2022 – Oct 2024",
        "focus": "Consulting Manager — Insurance & Banking",
        "bullets": [
            "Managed data science specialist projects across insurance and "
            "banking clients as consulting manager.",
            "Developed bespoke Python-based tools that enhanced customer "
            "acquisition, pricing, cross-selling, and retention strategies.",
        ],
    },
    {
        "title": "Data Scientist",
        "org": "Elucidate AI, Johannesburg",
        "dates": "Jan 2022 – Oct 2022",
        "focus": "Research & Development",
        "bullets": [
            "Developed an Automatic Speech Recognition (ASR) system.",
            "Built airtime-credit analytics models.",
        ],
    },
    {
        "title": "Machine Learning Engineer",
        "org": "Kriterion AI, Johannesburg",
        "dates": "Jun 2021 – Dec 2021",
        "focus": "Product Development",
        "bullets": [
            "Developed a digital-twin predictive-maintenance system using "
            "generative AI.",
        ],
    },
    {
        "title": "Actuarial Specialist — Complex Risk Products Valuation Analytics",
        "org": "Liberty, Johannesburg",
        "dates": "Jan 2016 – Jan 2019",
        "focus": "Valuations Actuary",
        "bullets": [
            "Owned quantification of approximately R7 billion of in-force "
            "liability.",
            "Hedged earnings against market risk.",
            "Led migration of valuation to a yield-curve basis across all risk "
            "products, engaging group-wide stakeholders on an approximately "
            "R300 million reserving impact and developing operational and "
            "market-risk controls.",
            "Assessed valuation model-change impacts, including notable work on "
            "an Income Protection extended-formula Prophet model — among the "
            "most complex parts of the group valuation model, involving "
            "simultaneous modelling and assumption change.",
        ],
    },
    {
        "title": "Actuarial Specialist — Complex Risk Product Development",
        "org": "Liberty, Johannesburg",
        "dates": "Aug 2010 – Dec 2015",
        "focus": "",
        "bullets": [
            "Implemented an as-and-when commission solution for the Lifestyle "
            "Protector product.",
            "Redeveloped the valuation model and profit-tested proposed changes.",
            "Served as the complex risk product quote-model expert.",
        ],
    },
]

EDUCATION = [
    {
        "title": "Master of Science (MSc), Computer Science",
        "org": "University of the Witwatersrand, Johannesburg",
        "dates": "Dec 2022",
        "note": "Dissertation: Exploring latent regularisation bias in "
        "disentangled representation learning.",
    },
    {
        "title": "Bachelor of Business Science (BBusSci), Actuarial Science in the "
        "field of Quantitative Finance",
        "org": "University of Cape Town, Cape Town",
        "dates": "Dec 2009",
        "note": "Quantitative Finance Project: Examining South African long-term implied "
        "equity volatility.",
    },
]

CERTIFICATIONS = [
    {
        "title": "Fellow of the Institute and Faculty of Actuaries (FIA), UK — "
        "Life Insurance",
        "org": "Institute and Faculty of Actuaries",
        "dates": "Dec 2018",
    },
    {
        "title": "Chartered Enterprise Risk Actuary (CERA)",
        "org": "CERA Global Association",
        "dates": "Dec 2018",
    },
]

ADDITIONAL = [
    "Gallup CliftonStrengths — Top 5 themes.",
    "References available on request.",
]
