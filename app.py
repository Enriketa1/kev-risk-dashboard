import json
import pandas as pd
import streamlit as st

st.set_page_config(page_title="KEV Risk Explorer", layout="wide")
st.title("CISA KEV Risk Explorer")
st.caption("Descriptive catalog analysis — not an exploitation probability model.")
uploaded = st.file_uploader("Upload official CISA KEV JSON", type=["json"])
if uploaded:
    try:
        payload = json.load(uploaded)
        df = pd.DataFrame(payload["vulnerabilities"])
        required = {"cveID", "vendorProject", "dateAdded"}
        if not required.issubset(df.columns):
            raise ValueError("Missing required KEV fields")
        df = df.drop_duplicates("cveID").copy()
        df["dateAdded"] = pd.to_datetime(df["dateAdded"], errors="coerce")
        df["vendorProject"] = df["vendorProject"].fillna("Unknown").astype(str)
        vendors = st.multiselect("Vendor", sorted(df["vendorProject"].unique()))
        view = df[df["vendorProject"].isin(vendors)] if vendors else df
        st.metric("Unique catalog CVEs", len(view))
        st.subheader("Top vendors in selected catalog")
        st.bar_chart(view["vendorProject"].value_counts().head(15))
        st.subheader("Catalog additions by month")
        dated = view.dropna(subset=["dateAdded"])
        st.line_chart(dated.groupby(dated["dateAdded"].dt.to_period("M").astype(str)).size())
        st.dataframe(view, use_container_width=True)
    except (ValueError, KeyError, TypeError) as exc:
        st.error(f"Invalid catalog: {exc}")
