import streamlit as st
import pandas as pd

# --- Sample Data ---
if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Item": "Rice", "Category": "Grains", "Quantity": 50, "Unit": "kg", "Min_Level": 10},
        {"Item": "Tamarind", "Category": "Spices", "Quantity": 5, "Unit": "kg", "Min_Level": 2},
        {"Item": "Potato", "Category": "Vegetables", "Quantity": 20, "Unit": "kg", "Min_Level": 5},
    ])

st.title("🍛 South Indian Restaurant Inventory Manager")

# --- Dashboard ---
st.subheader("📦 Current Inventory")
st.dataframe(st.session_state.inventory)

# --- Add Stock ---
st.subheader("➕ Add Stock")
item = st.selectbox("Select Item", st.session_state.inventory["Item"])
qty = st.number_input("Quantity to Add", min_value=1)
if st.button("Add"):
    st.session_state.inventory.loc[
        st.session_state.inventory["Item"] == item, "Quantity"
    ] += qty
    st.success(f"Added {qty} {item}")

# --- Use Stock (Sales/Wastage) ---
st.subheader("➖ Use Stock")
item_out = st.selectbox("Select Item to Deduct", st.session_state.inventory["Item"])
qty_out = st.number_input("Quantity to Deduct", min_value=1)
reason = st.text_input("Reason (e.g., 50 Dosas, Spoilage)")
if st.button("Deduct"):
    st.session_state.inventory.loc[
        st.session_state.inventory["Item"] == item_out, "Quantity"
    ] -= qty_out
    st.warning(f"Deducted {qty_out} {item_out} - {reason}")

# --- Alerts ---
st.subheader("⚠️ Low Stock Alerts")
low_stock = st.session_state.inventory[
    st.session_state.inventory["Quantity"] < st.session_state.inventory["Min_Level"]
]
if not low_stock.empty:
    st.error("Items running low:")
    st.dataframe(low_stock)
else:
    st.success("All stock levels are sufficient ✅")
