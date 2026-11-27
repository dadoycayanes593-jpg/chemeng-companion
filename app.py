import streamlit as st
from catalog import CALCULATORS
from styles import CSS

st.set_page_config(page_title="ChemEng Toolkit", page_icon="⚗️", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)

YEAR_TITLES = {
    1: "Foundations",
    2: "Transport & Thermo",
    3: "Reaction & Separation",
    4: "Design & Economics",
}

# ---------- Sidebar navigation ----------
with st.sidebar:
    st.markdown('<div class="brand">⚗️ ChemEng<span>Toolkit</span></div>',
                unsafe_allow_html=True)
    year = st.radio(
        "Study year",
        sorted(YEAR_TITLES),
        format_func=lambda y: f"Year {y} · {YEAR_TITLES[y]}",
    )
    year_calcs = [c for c in CALCULATORS if c["year"] == year]
    names = [c["name"] for c in year_calcs]
    choice = st.selectbox("Calculator", names)
    calc = year_calcs[names.index(choice)]

# ---------- Header ----------
st.markdown(
    f'<div class="hero"><p class="eyebrow">Year {year} · {calc["group"]}</p>'
    f'<h1>{calc["name"]}</h1></div>',
    unsafe_allow_html=True,
)
st.latex(calc["formula"])

# ---------- Inputs & results ----------
left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown('<p class="section">Inputs</p>', unsafe_allow_html=True)
    values = {}
    for spec in calc["inputs"]:
        values[spec["key"]] = st.number_input(
            f'{spec["label"]} ({spec["unit"]})',
            value=spec["default"],
            min_value=spec["min"],
            max_value=spec["max"],
            format="%.6g",
            key=f'{calc["name"]}-{spec["key"]}',
        )

with right:
    st.markdown('<p class="section">Results</p>', unsafe_allow_html=True)
    try:
        result = calc["func"](**values)
        cards = "".join(
            f'<div class="card"><span>{label}</span>'
            f'<strong>{result[key]:,.4g}</strong><em>{unit}</em></div>'
            for key, (label, unit) in calc["outputs"].items()
        )
        st.markdown(f'<div class="grid">{cards}</div>', unsafe_allow_html=True)
    except (ZeroDivisionError, ValueError, OverflowError):
        st.warning("Check your inputs. A value is zero, negative, or out of range "
                   "for this equation.")

    if calc.get("note"):
        st.info(calc["note"])
