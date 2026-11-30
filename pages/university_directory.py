# pages/university_directory.py — CareerAI University Directory
# Purpose: Comprehensive browse and filter interface for 26 accredited Pakistani universities

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import university_data
from modules import ui

# Safe page config (if run standalone)
try:
    st.set_page_config(
        page_title="CareerAI — Pakistani University Directory",
        page_icon="🏛️",
        layout="wide"
    )
except Exception:
    pass

# Apply styling and state
ui.load_custom_css()
ui.init_session_state()

# Auth Guard: Must be authenticated
ui.require_auth()

# Top Navbar
ui.render_navbar()

# Header
st.markdown(
"""<div style="margin-bottom: 1.5rem;">
<div class="pill-badge pill-emerald" style="margin-bottom: 0.5rem;">HEC ACCREDITED DIRECTORY</div>
<h1 style="margin-bottom: 0.35rem;">Pakistani Universities & Programs</h1>
<p style="color: #64748B; font-size: 0.98rem; margin-bottom: 0;">
Explore recognized institutions across Punjab, Sindh, Khyber Pakhtunkhwa, Balochistan, Islamabad, AJK, 
and Gilgit-Baltistan offering undergraduate computing, medical, engineering, and sciences degrees.
</p>
</div>""",
    unsafe_allow_html=True
)

# Search & Multi-Filter Controls in Glass Card
st.markdown(
"""<div class="glass-card" style="padding: 1.25rem 1.5rem; margin-bottom: 1.5rem;">
<div style="font-size: 0.82rem; font-weight: 700; color: #059669; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;">
Filter Institutions & Degree Offerings
</div>
</div>""",
    unsafe_allow_html=True
)

col_search, col_prov, col_city, col_disc = st.columns([2.2, 1.4, 1.4, 1.6])

with col_search:
    search_query = st.text_input(
        "🔍 Search",
        placeholder="e.g. NUST, FAST, LUMS, MBBS, Software",
        key="directory_search_input"
    )

with col_prov:
    all_provinces = ["All Provinces"] + [p["name"] for p in university_data.PROVINCES]
    selected_province = st.selectbox("📍 Province", all_provinces, key="directory_prov_filter")

with col_city:
    # Filter cities if province is selected
    if selected_province != "All Provinces":
        prov_obj = next((p for p in university_data.PROVINCES if p["name"] == selected_province), None)
        city_options = ["All Cities"] + (prov_obj["cities"] if prov_obj else [])
    else:
        city_options = ["All Cities"] + sorted(list({u["city"] for u in university_data.UNIVERSITIES}))
    selected_city = st.selectbox("🏙️ City", city_options, key="directory_city_filter")

with col_disc:
    category_options = ["All Disciplines", "Computer Science", "Medical", "Engineering", "Sciences"]
    selected_discipline = st.selectbox("🎓 Discipline", category_options, key="directory_discipline_filter")

# Filter Logic
filtered_universities = []
for uni in university_data.UNIVERSITIES:
    # Province filter
    if selected_province != "All Provinces":
        uni_prov = uni.get("province", "")
        if uni_prov.lower() != selected_province.lower():
            continue
    
    # City filter
    if selected_city != "All Cities":
        if uni.get("city", "").lower() != selected_city.lower():
            continue
    
    # Search query
    if search_query:
        q = search_query.strip().lower()
        name_match = q in uni.get("name", "").lower()
        city_match = q in uni.get("city", "").lower()
        prov_match = q in uni.get("province", "").lower()
        prog_match = any(q in p.get("name", "").lower() or q in p.get("degree", "").lower() for p in uni.get("programs", []))
        if not (name_match or city_match or prov_match or prog_match):
            continue
    
    # Discipline filter
    if selected_discipline != "All Disciplines":
        kw_list = university_data.PROGRAM_CATEGORIES.get(selected_discipline, [])
        has_prog = False
        for p in uni.get("programs", []):
            p_string = (p.get("name", "") + " " + p.get("degree", "")).lower()
            if any(k.lower() in p_string for k in kw_list):
                has_prog = True
                break
        if not has_prog:
            continue
            
    filtered_universities.append(uni)

# Results Count Banner
st.markdown(
f"""<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.25rem; margin-top: 1rem;">
<span style="color: #475569; font-size: 0.92rem;">
Showing <strong>{len(filtered_universities)}</strong> of {len(university_data.UNIVERSITIES)} accredited institutions
</span>
<span class="pill-badge pill-emerald">HEC Verified Data</span>
</div>""",
    unsafe_allow_html=True
)

# University Grid (2 Columns on Desktop)
if filtered_universities:
    col_u1, col_u2 = st.columns(2)
    for idx, uni in enumerate(filtered_universities):
        target_col = col_u1 if idx % 2 == 0 else col_u2
        with target_col:
            program_tags = "".join([
                f"<span class='program-tag highlight'>{p.get('degree')} in {p.get('name')}</span>" 
                for p in uni.get("programs", [])
            ])
            st.markdown(
f"""<div class="uni-card" style="margin-bottom: 1.25rem;">
<div class="uni-header">
<div>
<div class="uni-name">{uni['name']}</div>
<div class="uni-city">📍 {uni['city']}, {uni.get('province', 'Pakistan')}</div>
</div>
<span class="pill-badge pill-navy">{len(uni.get('programs', []))} Programs</span>
</div>
<div style="font-size: 0.78rem; font-weight: 700; color: #64748B; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.45rem;">
Offered Faculties:
</div>
<div class="programs-list">
{program_tags}
</div>
</div>""",
                unsafe_allow_html=True
            )
else:
    st.markdown(
"""<div class="glass-card" style="text-align: center; padding: 2.5rem; color: #64748B;">
<div style="font-size: 2.2rem; margin-bottom: 0.5rem;">🔍</div>
<h3>No Universities Found</h3>
<p>Try adjusting your search keywords, city, or discipline filters to see more results.</p>
</div>""",
        unsafe_allow_html=True
    )

st.write("")
st.markdown("---")

# Expandable HEC Verification Notes
with st.expander("ℹ️ Official Verification & Admission Guidelines", expanded=False):
    st.markdown("#### Higher Education Commission (HEC) Pakistan Compliance")
    for note in university_data.VERIFICATION_NOTES:
        st.markdown(f"- {note}")
    st.markdown(
"""<p style="font-size: 0.85rem; color: #64748B; margin-top: 0.5rem;">
<em>Note on institution fairness:</em> All universities in this directory (including NUML, LUMS, NUST, AKU, and public sector universities) 
are presented impartially based solely on program availability and location criteria.
</p>""",
        unsafe_allow_html=True
    )

# Footer
ui.render_footer()
