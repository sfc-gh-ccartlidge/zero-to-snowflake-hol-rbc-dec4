import streamlit as st

st.title("🚀 Getting Started")

st.markdown("Complete these steps before beginning the lab exercises.")

st.markdown("---")

st.header("Step 1: Log in to Snowflake")

st.info("""
Open your Snowflake URL and log in using SSO.
""")

st.markdown("---")

st.header("Step 2: Find your assigned number")

st.markdown("""
Each participant has a pre-assigned number and workspace. Find your name below and note your **number** — 
you'll use it throughout the entire lab.
""")

st.dataframe(
    {
        "#": [f"{i:02d}" for i in range(1, 49)],
        "Name": [
            "Allegritti, Joseph",
            "Bade, Guled",
            "Bandarupalli, Jayathi",
            "Beharry, Devan",
            "Chen, Shui",
            "Cheung, Sunny",
            "Danta, Sowmya",
            "Gholami, Maral",
            "Gumabon, Ronna",
            "Gumma, Amruta Varshini",
            "Gutierrez, Leonor",
            "Hua, Winnie",
            "Kaur, Prabjot",
            "Ko, Barbara",
            "Lagunju, Afolabi",
            "Lee, Sam",
            "Li, Helen",
            "Li, Lilian",
            "Li, Yongle",
            "Liang, Emma",
            "Liu, Duke",
            "Liu, Kangming",
            "Malthankar, Suyash",
            "Nano, Marc",
            "Nguyen, Don",
            "Oyadiran, Dami",
            "Pandeya, Rishi",
            "Qin, Richelle",
            "Radhakrishnan, Ranjeesh",
            "Renzetti, Will",
            "Shen, Nicole",
            "Shi, John",
            "Sisodia, Siya",
            "Song, Joey",
            "Sun, Emily",
            "Sze, Patrick",
            "Thomas, Joby",
            "Vlassov, Elena",
            "Wang, Cornelia",
            "Wang, Jianan",
            "Wang, Steven",
            "Weng, Yijun",
            "Xu, Yong",
            "Yun, Jin-Soo",
            "Zhao, Echo",
            "Zhao, Victoria",
            "Zhu, Frank",
            "Luo, Shirley",
        ],
        "Role": [f"TU30_ZERO_TO_SNOWFLAKE_LAB_USER_{i:02d}" for i in range(1, 49)],
        "Schema": [f"RETAIL_BANKING_{i:02d}" for i in range(1, 49)],
    },
    use_container_width=True,
    hide_index=True,
)

st.warning("Use **your assigned number** in every `USE ROLE` and `USE SCHEMA` command throughout the lab.")

st.markdown("---")

st.header("Step 3: Keep this guide open")

st.markdown("""
Keep this browser tab open throughout the lab:

👉 **https://zero-to-snowflake-hol-rbc-dec4.streamlit.app**

Use the sidebar to navigate between sections. Each section has:
- A **concept intro** explaining what you'll learn
- **Numbered exercises** with SQL to copy and run
- A **CoCo Sneak Peek** showing how Cortex Code could do it for you
""")

st.markdown("---")

st.success("""
## ✅ You're ready!

Head to **Section 1: Snowflake UI Tour** to begin the lab.
""")
