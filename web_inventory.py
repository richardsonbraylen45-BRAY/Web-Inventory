import streamlit as st

# Set up the visual page configuration
st.set_page_config(page_title="Office Inventory Manager", layout="centered")

st.title("📦 Office Inventory Manager")

# This creates a "memory" for the web page so our items don't disappear when we click buttons
if 'inventory' not in st.session_state:
    st.session_state.inventory = {}

st.write("---")

# Section 1: Add a New Item
st.header("1. Add a New Item")
new_item_name = st.text_input("Item Name").strip().title()

# We can put our inputs side-by-side using columns
col1, col2 = st.columns(2)
with col1:
    total_needed = st.number_input("Target Amount (How many should we have?)", min_value=0, step=1)
with col2:
    current_amount = st.number_input("Current Amount (How many do we have now?)", min_value=0, step=1)

if st.button("Add Item"):
    if new_item_name == "":
        st.warning("Please enter an item name.")
    elif new_item_name in st.session_state.inventory:
        st.warning(f"'{new_item_name}' is already in the inventory. Use the update section below.")
    else:
        st.session_state.inventory[new_item_name] = {
            "total_needed": total_needed,
            "current_amount": current_amount
        }
        st.success(f"Success! Added '{new_item_name}' to the inventory.")

st.write("---")

# Section 2: Update Existing Stock
st.header("2. Update Existing Stock")
if not st.session_state.inventory:
    st.info("Add some items above to start updating stock.")
else:
    # Creates a drop-down menu of all existing items
    item_to_update = st.selectbox("Select Item to Update", options=list(st.session_state.inventory.keys()))
    update_amount = st.number_input("Amount to Add or Remove (Use negative numbers to remove)", step=1, value=0)
    
    if st.button("Update Stock"):
        st.session_state.inventory[item_to_update]["current_amount"] += update_amount
        st.success(f"Updated! We now have {st.session_state.inventory[item_to_update]['current_amount']} '{item_to_update}' in the office.")

st.write("---")

# Section 3: View Full Inventory
st.header("3. Current Inventory")
if not st.session_state.inventory:
    st.info("The inventory is currently empty.")
else:
    # We compile the data into a list so Streamlit can build a nice table
    inventory_data = []
    for name, details in st.session_state.inventory.items():
        current = details['current_amount']
        target = details['total_needed']
        
        # Calculate if we are running low
        if current >= target:
            status = "✅ Fully Stocked"
        else:
            status = f"⚠️ Need {target - current} more"
        
        inventory_data.append({
            "Item Name": name,
            "Current Stock": current,
            "Target Stock": target,
            "Status": status
        })
    
    # Display the table on the web page
    st.table(inventory_data)