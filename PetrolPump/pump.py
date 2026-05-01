import streamlit as st

# -----------------------------
# ⛽ Petrol Pump Billing System
# -----------------------------

# Step 1: Setup Data
fuels = {
    "Petrol": 110,
    "Diesel": 95
}

# Step 2: Streamlit Setup
st.set_page_config(page_title="Petrol Pump Billing System", page_icon="⛽", layout="centered")

st.title("⛽ Petrol Pump Billing System")
st.write("Welcome! Select your fuel type, enter litres, and get your bill instantly.")

# Step 3: Display Fuel Options
st.markdown("### Available Fuel Types")
for fuel, price in fuels.items():
    st.write(f"**{fuel}** → ₹{price} per litre")

# Step 4: User Input
fuel_type = st.selectbox("Choose Fuel Type:", list(fuels.keys()))
litres = st.number_input("Enter number of litres to fill:", min_value=0.0, max_value=100.0, step=0.5)

# Step 5: Calculate Bill
def calculate_bill(fuel_type, litres):
    price_per_litre = fuels[fuel_type]
    subtotal = litres * price_per_litre
    discount = 200 if litres > 50 else 0
    total = subtotal - discount
    return price_per_litre, subtotal, discount, total

# Step 6: Show Receipt
if st.button("🧾 Generate Receipt"):
    if litres <= 0:
        st.error("❌ Invalid input. Litres must be greater than 0.")
    else:
        price, subtotal, discount, total = calculate_bill(fuel_type, litres)

        st.subheader("🧾 Receipt")
        st.markdown("---")
        st.write(f"**Fuel Type:** {fuel_type}")
        st.write(f"**Litres Filled:** {litres}")
        st.write(f"**Price per Litre:** ₹{price}")
        st.write(f"**Subtotal:** ₹{subtotal}")
        st.write(f"**Discount:** ₹{discount}")
        st.write(f"**Total Payable:** ₹{total}")
        st.markdown("---")

        if discount > 0:
            st.success("🎉 You received a ₹200 discount for filling more than 50 litres!")
        else:
            st.info("Fill more than 50 litres to get a ₹200 discount.")

        st.balloons()

st.caption("Made with ❤️ using Streamlit")