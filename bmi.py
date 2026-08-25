import streamlit as st

st.title("BMI Calculator")
st.caption("Check your BMI and discover your healthy weight range ✨")

with st.form("bmi_calculator"):
    weight = st.number_input("Enter your weight (kg)", min_value=0.0)
    height = st.number_input("Enter your height (m)", min_value=0.0)
    
    submitted = st.form_submit_button("Calculate BMI")
    
    if submitted and height > 0:
        bmi = weight / (height ** 2)
    st.write(f"Your BMI is: {bmi:.2f}")

    # Healthy weight range
    min_weight = 18.5 * (height ** 2)
    max_weight = 24.9 * (height ** 2)

    st.info(
        f"💡 Healthy weight range for your height: "
        f"{min_weight:.1f} kg - {max_weight:.1f} kg"
    )

    # Determine BMI category
    if bmi < 18.5:
        st.warning("⚠️ You are underweight")
        st.write(
            f"You need about {min_weight - weight:.1f} kg "
            f"to reach the normal range."
        )

    elif bmi < 25:
        st.success("✅ You have a normal weight")
        st.write("🌟 Great! Your BMI is within the healthy range.")

    elif bmi < 30:
        st.warning("⚠️ You are overweight")
        st.write(
            f"You need to lose about {weight - max_weight:.1f} kg "
            f"to reach the normal range."
        )

    else:
        st.error("🔴 Your BMI is in the obesity range")
        st.write(
            f"You need to lose about {weight - max_weight:.1f} kg "
            f"to reach the normal range."
        )

    # Display BMI chart
    st.markdown("""
    ### BMI Categories:
    - Underweight: < 18.5
    - Normal weight: 18.5 - 24.9
    - Overweight: 25 - 29.9
    - Obese: ≥ 30
    """)
