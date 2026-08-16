import streamlit as st
import requests

st.set_page_config(page_title="Organ Allocation System", layout="wide")

st.title("🫀 Organ Allocation Command Center")
st.markdown("Live spatial matching engine powered by PostGIS and FastAPI.")

st.divider()

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Run Allocation")
    organ_id = st.text_input("Enter Available Organ ID:")
    run_match = st.button("Find Best Matches", type="primary")

with col2:
    st.subheader("Live Results")
    if run_match:
        if organ_id:
            with st.spinner("Calculating spatial distances and HLA overlaps..."):
                try:
                    # Call your FastAPI backend!
                    response = requests.get(f"http://127.0.0.1:8000/organs/{organ_id}/matches")
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.success(f"Found optimal recipients for: **{data['organ']}**")
                        
                        # Streamlit automatically turns this JSON list into a beautiful table
                        st.dataframe(data["top_matches"], use_container_width=True)
                    else:
                        st.error("Organ not found! It may have expired or the ID is incorrect.")
                except Exception as e:
                    st.error("Could not connect to the engine. Is your FastAPI server running?")
        else:
            st.warning("Please enter an Organ ID first.")
