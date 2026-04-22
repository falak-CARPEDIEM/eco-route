import streamlit as st
import database
import pandas as pd

def render():
    st.header("My Orders")
    st.write("View the history of products you have redeemed using your Green Credits.")
    
    user_id = st.session_state.user['user_id']
    orders = database.get_user_orders(user_id)
    
    if orders:
        for o in orders:
            st.markdown(f"""
            <div class='metric-card'>
                <div style='display: flex; justify-content: space-between; align-items: start;'>
                    <div>
                        <h4 style='margin: 0;'>{o['product_name']}</h4>
                        <p style='font-size: 0.8em;'>Order Date: {o['order_date'][:16]}</p>
                    </div>
                    <div style='background: #E8F5E9; color: var(--secondary); padding: 4px 12px; border-radius: 12px; font-size: 0.8em; font-weight: 600;'>
                        {o['status']}
                    </div>
                </div>
                <hr style='margin: 10px 0;'>
                <p style='font-weight: 600;'>Redeemed for {o['credit_cost']} Credits</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
    else:
        st.info("You haven't made any redemptions yet. Visit the Eco Marketplace to browse products!")
