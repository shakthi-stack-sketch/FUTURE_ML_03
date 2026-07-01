import streamlit as st

def apply_styles(dark_mode=False, authenticated=True):
    theme = {
        "bg_gradient": "#F8FAFC",
        "card_bg": "#FFFFFF",
        "card_border": "#D1D5DB",
        "text_color": "#111827",
        "sub_text": "#6B7280",
        "primary": "#4F46E5",
        "accent": "#7C3AED",
        "success": "#10B981",
        "danger": "#EF4444",
        "gradient_primary": "linear-gradient(90deg, #4F46E5 0%, #7C3AED 100%)",
        "gradient_hero": "linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%)",
        "shadow": "rgba(17, 24, 39, 0.05)",
        "sidebar_bg": "#FFFFFF",
        "badge_success_bg": "rgba(16, 185, 129, 0.1)",
        "badge_success_text": "#10B981",
        "badge_primary_bg": "rgba(79, 70, 229, 0.1)",
        "badge_primary_text": "#4F46E5"
    }
    
    sidebar_css = ""
    if not authenticated:
        sidebar_css = """
        section[data-testid="stSidebar"] {
            display: none !important;
        }
        section.main [data-testid="stVerticalBlock"] {
            max-width: 600px !important;
            margin: 0 auto !important;
            padding-top: 2rem !important;
        }
        """
    
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
    
    {sidebar_css}
    
    /* Hide empty markdown container placeholders holding only style/meta tags */
    div[data-testid="element-container"]:has(style) {{
        display: none !important;
        height: 0px !important;
        margin: 0px !important;
        padding: 0px !important;
    }}
    div.stMarkdown:has(style) {{
        display: none !important;
    }}
    
    html, body, [class*="css"], .stApp {{
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}
    
    .stApp {{
        background: {theme['bg_gradient']};
        color: {theme['text_color']};
    }}
    
    /* Force text visibility and colors */
    label, 
    div[data-testid="stWidgetLabel"] p, 
    .stWidgetLabel,
    div[data-testid="stWidgetLabel"] > div,
    span[data-testid="stWidgetLabel"] {{
        color: {theme['text_color']} !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
    }}
    
    .stMarkdown p, .stMarkdown li, .stMarkdown span {{
        color: {theme['text_color']} !important;
    }}
    
    h1, h2, h3, h4, h5, h6,
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4, .stMarkdown h5, .stMarkdown h6 {{
        color: {theme['text_color']} !important;
        font-weight: 700 !important;
    }}
    
    /* Hero container banner */
    .hero-container {{
        background: {theme['gradient_hero']};
        border-radius: 20px;
        padding: 40px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 15px 35px 0 rgba(79, 70, 229, 0.2);
        margin-bottom: 25px;
        color: #FFFFFF !important;
        position: relative;
        overflow: hidden;
    }}
    
    .hero-container * {{
        color: #FFFFFF !important;
    }}
    
    .hero-title {{
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        margin-bottom: 10px;
    }}
    
    .hero-subtitle {{
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 12px;
        letter-spacing: -0.02em;
    }}
    
    .hero-tagline {{
        font-size: 1.05rem;
        color: rgba(255, 255, 255, 0.85) !important;
        max-width: 650px;
        line-height: 1.5;
        margin-bottom: 25px;
    }}

    /* Global Card styling */
    .metric-card {{
        background: {theme['card_bg']};
        border-radius: 16px;
        padding: 20px;
        border: 1px solid {theme['card_border']};
        box-shadow: 0 4px 20px 0 {theme['shadow']};
        text-align: left;
        margin-bottom: 20px;
        transition: transform 0.2s ease;
        color: {theme['text_color']} !important;
    }}
    
    .metric-card:hover {{
        transform: translateY(-3px);
    }}
    
    .metric-value {{
        font-size: 2.1rem;
        font-weight: 700;
        color: {theme['text_color']} !important;
        line-height: 1.1;
    }}
    
    .metric-label {{
        font-size: 0.8rem;
        color: {theme['sub_text']} !important;
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 0.05em;
        margin-top: 4px;
    }}
    
    /* Header Styles */
    .main-header {{
        font-size: 2.2rem;
        font-weight: 700;
        color: {theme['text_color']} !important;
        letter-spacing: -0.02em;
        margin-bottom: 0.25rem;
    }}
    
    .sub-header {{
        font-size: 1.05rem;
        color: {theme['sub_text']} !important;
        margin-bottom: 2rem;
        font-weight: 400;
    }}
    
    /* Glassmorphic Containers */
    .glass-container {{
        background: {theme['card_bg']};
        border-radius: 16px;
        padding: 24px;
        border: 1px solid {theme['card_border']};
        box-shadow: 0 4px 20px 0 {theme['shadow']};
        margin-bottom: 20px;
        color: {theme['text_color']} !important;
    }}
    
    /* Style only actual container border wrappers to prevent blank cards */
    div.stVerticalBlockBorderWrapper {{
        background-color: {theme['card_bg']} !important;
        border: 1px solid {theme['card_border']} !important;
        box-shadow: 0 4px 20px {theme['shadow']} !important;
        border-radius: 16px !important;
        padding: 24px !important;
    }}
    
    /* Skill Tags */
    .skill-tag {{
        display: inline-block;
        padding: 6px 14px;
        border-radius: 9999px;
        font-size: 0.85rem;
        font-weight: 500;
        margin: 4px;
        border: 1px solid {theme['card_border']};
        background: {theme['card_bg']};
        color: {theme['text_color']} !important;
    }}
    
    .skill-tag-matched {{
        background: {theme['badge_success_bg']} !important;
        color: {theme['badge_success_text']} !important;
        border-color: rgba(16, 185, 129, 0.2) !important;
    }}
    
    .skill-tag-missing {{
        background: rgba(239, 68, 68, 0.1) !important;
        color: {theme['danger']} !important;
        border-color: rgba(239, 68, 68, 0.2) !important;
    }}
    
    /* Custom Badges */
    .badge {{
        display: inline-block;
        padding: 5px 12px;
        border-radius: 8px;
        font-weight: 600;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }}
    
    .badge-high {{
        background: {theme['badge_success_bg']} !important;
        color: {theme['badge_success_text']} !important;
        border: 1px solid rgba(16, 185, 129, 0.2) !important;
    }}
    
    .badge-mid {{
        background: {theme['badge_primary_bg']} !important;
        color: {theme['badge_primary_text']} !important;
        border: 1px solid rgba(79, 70, 229, 0.2) !important;
    }}
    
    .badge-low {{
        background: rgba(239, 68, 68, 0.1) !important;
        color: {theme['danger']} !important;
        border: 1px solid rgba(239, 68, 68, 0.2) !important;
    }}
    
    /* DataFrame tables styling */
    div[data-testid="stDataFrame"] {{
        background: {theme['card_bg']} !important;
        border-radius: 16px !important;
        border: 1px solid {theme['card_border']} !important;
        padding: 10px !important;
        box-shadow: 0 4px 20px {theme['shadow']} !important;
    }}
    
    /* Sidebar adjustments (Light Mode) */
    section[data-testid="stSidebar"] {{
        background: {theme['sidebar_bg']} !important;
        border-right: 1px solid {theme['card_border']} !important;
        color: {theme['text_color']} !important;
    }}
    
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p, 
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2, 
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h5 {{
        color: {theme['text_color']} !important;
    }}
    
    /* Sidebar navigation list radio */
    div[data-testid="stSidebar"] div[data-testid="stRadio"] [role="radiogroup"] {{
        gap: 6px;
    }}
    div[data-testid="stSidebar"] div[data-testid="stRadio"] [role="radiogroup"] label {{
        padding: 10px 16px !important;
        border-radius: 10px !important;
        background-color: transparent !important;
        color: {theme['sub_text']} !important;
        font-weight: 500 !important;
        margin-bottom: 2px !important;
        width: 100% !important;
        display: flex !important;
        align-items: center !important;
    }}
    div[data-testid="stSidebar"] div[data-testid="stRadio"] [role="radiogroup"] label:hover {{
        background-color: #F1F5F9 !important;
        color: {theme['text_color']} !important;
    }}
    div[data-testid="stSidebar"] div[data-testid="stRadio"] [role="radiogroup"] label:has(input[checked]) {{
        background: {theme['gradient_primary']} !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.3) !important;
    }}
    div[data-testid="stSidebar"] div[data-testid="stRadio"] [role="radiogroup"] label:has(input[checked]) * {{
        color: #FFFFFF !important;
    }}
    
    /* Hide circular radio buttons safely without hiding labels */
    div[data-testid="stSidebar"] div[data-testid="stRadio"] [role="radiogroup"] label span[data-baseweb="radio"] {{
        display: none !important;
    }}
    div[data-testid="stSidebar"] div[data-testid="stRadio"] [role="radiogroup"] div[data-testid="stRadioButtonIndicator"] {{
        display: none !important;
    }}
    
    /* File Drop Zone styling */
    div[data-testid="stFileUploader"] {{
        background: {theme['card_bg']} !important;
        border: 2px dashed {theme['card_border']} !important;
        border-radius: 16px !important;
        padding: 24px !important;
    }}
    
    /* Progress bar colors */
    div[role="progressbar"] > div {{
        background-image: {theme['gradient_primary']} !important;
    }}
    
    /* TEXT INPUTS, TEXT AREAS, SELECTS (WHITE BACKGROUND, BLACK TEXT, VISIBLE CURSOR) */
    div[data-baseweb="select"] > div {{
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: 1px solid #D1D5DB !important;
    }}
    
    div[data-baseweb="select"] span {{
        color: #111827 !important;
    }}
    
    div[data-testid="stTextInput"] input,
    div[data-testid="stTextArea"] textarea,
    div[data-testid="stNumberInput"] input,
    div[data-baseweb="input"] input,
    div[data-baseweb="textarea"] textarea,
    input, textarea {{
        background-color: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #111827 !important;
        border: 1px solid #D1D5DB !important;
        border-radius: 10px !important;
        padding: 8px 12px !important;
    }}
    
    /* Text input selection */
    input::selection, textarea::selection {{
        background-color: #C7D2FE !important;
        color: #111827 !important;
    }}
    
    /* Placeholders must be dark gray and visible */
    input::placeholder, textarea::placeholder,
    div[data-testid="stTextInput"] input::placeholder,
    div[data-testid="stTextArea"] textarea::placeholder {{
        color: #6B7280 !important;
        -webkit-text-fill-color: #6B7280 !important;
        opacity: 1 !important;
    }}
    
    /* DROPDOWNS PORTAL OPTIONS STYLING (WHITE BACKGROUND, BLACK TEXT) */
    div[data-baseweb="menu"],
    ul[role="listbox"],
    div[role="listbox"],
    div[data-baseweb="popover"],
    [data-baseweb="menu"] li {{
        background-color: #FFFFFF !important;
        color: #111827 !important;
    }}
    
    /* Dropdown option items */
    li[role="option"],
    div[role="option"] {{
        color: #111827 !important;
        background-color: #FFFFFF !important;
    }}
    
    /* Dropdown options text selection/hover */
    li[role="option"]:hover,
    div[role="option"]:hover,
    li[aria-selected="true"],
    li[aria-selected="true"]:hover {{
        background-color: #F1F5F9 !important;
        color: #111827 !important;
    }}
    
    /* Force dropdown menu hierarchy elements to be black text */
    div[data-baseweb="menu"] * {{
        color: #111827 !important;
    }}
    
    /* BUTTON STYLING (Proper contrast, visible text, rounded corners) */
    button, 
    button[kind="secondary"], 
    button[kind="primary"],
    div[data-testid="stButton"] button {{
        border-radius: 10px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        padding: 8px 20px !important;
    }}
    
    /* Secondary/Default buttons */
    button[kind="secondary"],
    div[data-testid="stButton"] button:not([kind="primary"]) {{
        background-color: #FFFFFF !important;
        color: #4F46E5 !important;
        border: 1px solid #D1D5DB !important;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important;
    }}
    
    button[kind="secondary"]:hover,
    div[data-testid="stButton"] button:not([kind="primary"]):hover {{
        background-color: #F8FAFC !important;
        border-color: #4F46E5 !important;
        color: #4F46E5 !important;
        transform: translateY(-1px) !important;
    }}
    
    /* Primary buttons */
    button[kind="primary"],
    div[data-testid="stButton"] button[kind="primary"] {{
        background: {theme['gradient_primary']} !important;
        color: #FFFFFF !important;
        border: none !important;
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.35) !important;
    }}
    
    button[kind="primary"]:hover,
    div[data-testid="stButton"] button[kind="primary"]:hover {{
        background: linear-gradient(90deg, #4338CA 0%, #6D28D9 100%) !important;
        color: #FFFFFF !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 18px rgba(79, 70, 229, 0.45) !important;
    }}
    
    /* Sidebar buttons contrast fixes */
    section[data-testid="stSidebar"] button {{
        background-color: #FFFFFF !important;
        color: #111827 !important;
        border: 1px solid #D1D5DB !important;
    }}
    section[data-testid="stSidebar"] button:hover {{
        background-color: #F1F5F9 !important;
        border-color: #4F46E5 !important;
        color: #4F46E5 !important;
    }}
    
    </style>
    """, unsafe_allow_html=True)
