import streamlit as st

st.title("📋 Agenda")

st.markdown("**Zero to Snowflake Hands-on Lab — December 4, 2026**")

st.markdown("---")

st.subheader("Morning — Zero to Snowflake (hands-on)")

st.markdown("""
| Time | Duration | Topic |
|------|----------|-------|
| 9:00 AM | 5 min | **Welcome & Introductions** |
| 9:05 AM | 20 min | **Snowflake UI Tour** — Navigate Snowsight, set context, explore data |
| 9:25 AM | 40 min | **Querying & Analytics** — Joins, aggregations, window functions |
| 10:05 AM | 20 min | **Results Cache & Cloning** — Caching layers, zero-copy clones |
| 10:25 AM | 15 min | **Time Travel & UNDROP** — Historical queries, data recovery |
| 10:40 AM | 10 min | ☕ **Break** |
| 10:50 AM | 5 min | **Marketplace Data** — Quick look at subscribing to free data |
| 10:55 AM | 20 min | **Governance** — Masking policies, row access policies |
| 11:15 AM | 20 min | **Streamlit in Snowflake** — Build an interactive dashboard |
| 11:35 AM | 10 min | **Quick Questions** |
| 11:45 AM | 30 min | 🍕 **Lunch** |
""")

st.subheader("Afternoon — Cortex Analyst Deep Dive (hands-on)")

st.markdown("""
| Time | Duration | Topic |
|------|----------|-------|
| 12:15 PM | 15 min | **Cortex Analyst Overview** |
| 12:30 PM | 40 min | **Lab 1: Build your first semantic view** |
| 1:10 PM | 40 min | **Lab 2: Query, improve, and validate** |
| 1:50 PM | 10 min | **RBC Enablement & Close** — Access/onboarding, materials, next steps |
| 2:00 PM | — | **End** |
""")

st.markdown("---")

st.info("""
**Total time:** ~5 hours (including breaks and lunch)

**Format:**
- Each section combines brief instructor guidance with hands-on exercises
- Follow along with the instructor — raise your hand if you need help
- CoCo Sneak Peeks in each section show how Cortex Code can accelerate your workflow
""")
