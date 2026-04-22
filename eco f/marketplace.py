import streamlit as st
import database


def render():
    st.markdown(
        """
    <div class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Rewards Store</div>
                <h1>Redeem green credits for practical eco products.</h1>
                <p style="margin-top: 0.8rem; max-width: 620px; color: rgba(255,255,255,0.82);">
                    Your sustainability points now feel more tangible, with a cleaner catalogue view that works well across screen sizes.
                </p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    user_id = st.session_state.user["user_id"]
    user = database.get_user_by_id(user_id)
    credits = user["green_credits"]

    st.markdown(
        f"""
    <div class='token-balance' style='margin-bottom: 25px;'>
        <span style='color: var(--text-light); font-weight: 600;'>AVAILABLE BALANCE</span><br>
        <span class='amount'>🌱 {credits} Credits</span>
    </div>
    """,
        unsafe_allow_html=True,
    )

    products = database.get_all_products()
    if products:
        cols = st.columns(2)
        for idx, product in enumerate(products):
            with cols[idx % 2]:
                st.markdown(
                    f"""
                    <div class='metric-card showcase-card' style='display: flex; flex-direction: column; justify-content: space-between;'>
                        <div class='showcase-icon'>🛍️</div>
                        <div>
                            <h4 style='margin-bottom: 5px;'>{product['product_name']}</h4>
                            <p style='font-size: 0.9em; margin-bottom: 15px;'>{product['description']}</p>
                            <hr style='margin: 10px 0;'>
                            <p style='font-weight: 700; color: var(--primary-dark); font-size: 1.1em;'>Cost: {product['credit_cost']} Credits</p>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"Redeem {product['product_name']}", key=f"redeem_{product['product_id']}", use_container_width=True):
                    if credits >= product["credit_cost"]:
                        success, message = database.purchase_product(user_id, product["product_id"], product["credit_cost"])
                        if success:
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)
                    else:
                        st.error("Insufficient Green Credits.")
                st.markdown("<br>", unsafe_allow_html=True)
    else:
        st.info("No products currently available in the marketplace.")
