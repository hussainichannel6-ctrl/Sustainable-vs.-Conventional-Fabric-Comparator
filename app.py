import streamlit as st

st.set_page_config(
    page_title="Sustainable vs. Conventional Fabric Comparator",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 Sustainable vs. Conventional Fabric Comparator")
st.subheader("Compare four fabrics")
st.write(
    "This app compares Organic Cotton, Regular Cotton, Recycled Polyester, "
    "and Bamboo (Viscose) based on water use, cost, and durability."
)

# Ratings are illustrative classroom scores from 1 to 5.
# Water use and cost: 1 = low, 5 = high.
# Durability: 1 = low, 5 = high.
fabrics = {
    "Organic Cotton": {
        "Water Use": 4,
        "Cost": 4,
        "Durability": 4,
        "Details": "Often grown without synthetic pesticides and fertilizers. "
                   "Water demand can still be significant depending on location and irrigation."
    },
    "Regular Cotton": {
        "Water Use": 5,
        "Cost": 2,
        "Durability": 4,
        "Details": "Commonly available and usually affordable. Conventional cotton cultivation "
                   "can require substantial water and agricultural chemicals."
    },
    "Recycled Polyester": {
        "Water Use": 1,
        "Cost": 3,
        "Durability": 5,
        "Details": "Made from recycled plastic or textile waste. It generally has lower water "
                   "demand than cotton and good durability, but may release microfibres."
    },
    "Bamboo (Viscose)": {
        "Water Use": 2,
        "Cost": 4,
        "Durability": 3,
        "Details": "Bamboo grows quickly, but most soft bamboo fabric is chemically processed "
                   "into viscose. Processing methods affect its environmental impact."
    }
}

st.sidebar.header("Comparison Settings")
selected_fabrics = st.sidebar.multiselect(
    "Select fabrics:",
    options=list(fabrics.keys()),
    default=list(fabrics.keys())
)

metric = st.sidebar.selectbox(
    "Select comparison:",
    ["Water Use", "Cost", "Durability"]
)

if not selected_fabrics:
    st.info("Please select at least one fabric from the sidebar.")
    st.stop()

st.header("1. Side-by-Side Comparison")
st.caption(
    "Water Use and Cost: 1 = low, 5 = high. "
    "Durability: 1 = low, 5 = high."
)

# Display the comparison using Streamlit columns and metrics only.
header = st.columns([2, 1, 1, 1])
header[0].markdown("**Fabric**")
header[1].markdown("**Water Use**")
header[2].markdown("**Cost**")
header[3].markdown("**Durability**")

for fabric_name in selected_fabrics:
    values = fabrics[fabric_name]
    row = st.columns([2, 1, 1, 1])
    row[0].write(fabric_name)
    row[1].write(f"{values['Water Use']}/5")
    row[2].write(f"{values['Cost']}/5")
    row[3].write(f"{values['Durability']}/5")

st.header("2. Fabric Chart")
chart_values = [fabrics[name][metric] for name in selected_fabrics]
st.write(f"Selected factor: **{metric}**")
st.bar_chart(
    {"Score": chart_values},
    x=None,
    y="Score",
    height=300
)
st.caption("The chart bars follow the same order as the selected fabrics listed above.")

st.header("3. Fabric Details")
for fabric_name in selected_fabrics:
    with st.expander(fabric_name):
        values = fabrics[fabric_name]
        st.write(values["Details"])
        c1, c2, c3 = st.columns(3)
        c1.metric("Water Use", f"{values['Water Use']}/5")
        c2.metric("Cost", f"{values['Cost']}/5")
        c3.metric("Durability", f"{values['Durability']}/5")

st.header("4. Key Findings")
st.markdown("""
- **Organic Cotton:** Uses more sustainable farming practices, but may still need considerable water.
- **Regular Cotton:** Usually affordable, but can have high water demand.
- **Recycled Polyester:** Has low water demand and strong durability, but is plastic-based.
- **Bamboo (Viscose):** Comes from a fast-growing plant, but chemical processing affects sustainability.
""")

st.warning(
    "These are simplified educational ratings, not exact scientific measurements. "
    "Actual water use, cost, and durability depend on supplier, location, manufacturing "
    "process, fabric quality, and care."
)

st.caption("Student Project | Roll Number: 25TE081")
