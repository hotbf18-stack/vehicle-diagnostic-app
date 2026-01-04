import streamlit as st

st.set_page_config(page_title="Vehicle Diagnostic Checklist", layout="centered")

st.title("🚗 Vehicle Diagnostic Checklist")

st.header("Vehicle Information")
col1, col2 = st.columns(2)
with col1:
    vehicle_make = st.text_input("Vehicle Make", placeholder="e.g., Toyota")
    vehicle_model = st.text_input("Vehicle Model", placeholder="e.g., Corolla Cross")
with col2:
    vehicle_year = st.number_input("Vehicle Year", min_value=1900, max_value=2030, value=2023, step=1)
    vehicle_mileage = st.number_input("Current Mileage (km)", min_value=0, step=1000)

st.header("Symptom Description")
symptoms = st.text_area("Describe the problem(s) or symptoms", height=100, placeholder="e.g., Car not starting, no crank sound...")

st.header("Diagnostic Checklist")

categories = {
    "Exterior Inspection": [
        "Headlights, taillights, brake lights, turn signals working",
        "Tires: tread depth, pressure, damage, uneven wear",
        "Windshield wipers and washers functional",
        "Body: damage, rust, leaks",
        "Mirrors adjusted and intact"
    ],
    "Under the Hood": [
        "Battery terminals clean and secure",
        "Engine oil level and condition",
        "Coolant level",
        "Brake fluid level",
        "Transmission/power steering fluid level",
        "Belts and hoses: no cracks or leaks",
        "Air filter condition",
        "Visible leaks under engine"
    ],
    "Engine & Starting": [
        "Engine cranks normally",
        "Engine starts easily",
        "Smooth idle, no rough running",
        "No unusual engine noises",
        "Check engine light status"
    ],
    "Electrical Systems": [
        "Dashboard gauges functioning",
        "Warning lights behavior",
        "Interior/exterior lights",
        "Power windows, locks, mirrors",
        "Radio/infotainment system"
    ],
    "Brakes": [
        "Brake pedal feel (firm, not spongy)",
        "No grinding/squealing noises",
        "Parking brake holds",
        "ABS/traction control lights"
    ],
    "Transmission & Drivetrain": [
        "Smooth gear shifting",
        "No slipping or hesitation",
        "Clutch operation (if manual)",
        "No unusual drivetrain noises"
    ],
    "Suspension & Steering": [
        "No excessive steering wheel play",
        "No vibrations while driving",
        "Suspension noises over bumps",
        "Vehicle tracks straight"
    ],
    "Test Drive (if safe)": [
        "Smooth acceleration",
        "Effective and straight braking",
        "No pulling to one side",
        "Stable handling in turns"
    ]
}

# Use full item text in a safe key
checked = {}

for category, items in categories.items():
    st.subheader(category)
    for item in items:
        safe_key = f"{category}|||{item}"
        checked[safe_key] = st.checkbox(item, key=safe_key)

if st.button("Generate Diagnostic Report"):
    st.markdown("---")
    st.header("📋 Diagnostic Report")
    
    year_str = str(vehicle_year) if vehicle_year > 1900 else ""
    st.write(f"**Vehicle:** {year_str} {vehicle_make} {vehicle_model}".strip())
    st.write(f"**Mileage:** {f'{vehicle_mileage:,} km' if vehicle_mileage > 0 else 'Not provided'}")
    st.write(f"**Symptoms:** {symptoms or 'None provided'}")

    st.subheader("✅ Completed Checks")
    completed = [safe_key.split("|||", 1)[1] for safe_key, is_checked in checked.items() if is_checked]
    if completed:
        for item in completed:
            st.write(f"- {item}")
    else:
        st.info("No items marked as completed yet.")

    st.subheader("❌ Pending Items")
    pending = [safe_key.split("|||", 1)[1] for safe_key, is_checked in checked.items() if not is_checked]
    if pending:
        for item in pending:
            st.write(f"- {item}")
    else:
        st.success("All checks completed! 🎉")

    st.info("Reference tool only — consult a professional mechanic.")

st.caption("Made with ❤️ using Streamlit")
