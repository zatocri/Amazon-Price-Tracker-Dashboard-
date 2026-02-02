import streamlit as st
import pandas as pd
import plotly.express as px
from database import add_product, get_tracked_products, get_price_history
import time # Add this import
from run_scraper import run_spider # Import our new script

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Amazon Price Monitor",
    page_icon="🛒",
    layout="wide"
)

# --- CUSTOM CSS (For a cleaner look) ---
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
    }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR: CONTROLS ---
with st.sidebar:
    st.title("🛒 Control Panel")
    st.write("Add a new product to track:")

    new_url = st.text_input("Paste Amazon URL:", placeholder="https://amazon.com/dp/...")

    if st.button("Track Product", type="primary"):
        if "amazon" in new_url:
            add_product(new_url)
            st.success("✅ Added! It will appear after the next scrape.")
            st.rerun()  # Refresh immediately
        else:
            st.error("Please enter a valid Amazon URL.")

    st.markdown("---")
    st.info("💡 **Tip:** Run `scrapy crawl amazon` in your terminal to update prices.")

    st.markdown("---")

    # THE NEW REFRESH BUTTON
    st.write("### 🔄 Update Prices")
    if st.button("Run Scraper Now"):
        with st.spinner("🕷️ Spider is crawling Amazon... (This takes ~10 seconds)"):
            success, message = run_spider()

        if success:
            st.success(message)
            time.sleep(1)  # Give the user a moment to see the success message
            st.rerun()  # Refresh the page to show new data
        else:
            st.error(message)

# --- MAIN DASHBOARD ---
st.title("📊 Product Price Tracker")

# 1. Fetch Products
products = get_tracked_products()  # Now returns (url, name)

if not products:
    st.warning("Your dashboard is empty! Add a product in the sidebar to start.")
else:
    # 2. Iterate through each product
    for url, name in products:

        # Clean up the name if it's the default placeholder
        display_name = name if name != "Pending Scrape..." else f"New Item ({url[:30]}...)"

        with st.expander(f"📦 {display_name}", expanded=True):

            # 3. Get History Data
            history = get_price_history(url)

            if not history:
                st.warning("Waiting for data... Run the scraper!")
                continue

            # Prepare Dataframe
            df = pd.DataFrame(history, columns=["Date", "Price"])
            df["Date"] = pd.to_datetime(df["Date"])
            df = df.sort_values("Date")

            # 4. CALCULATE METRICS
            latest_price = df.iloc[-1]["Price"]

            # Calculate delta (change from previous price)
            if len(df) > 1:
                prev_price = df.iloc[-2]["Price"]
                price_change = latest_price - prev_price
                delta_color = "inverse"  # Green if price went DOWN (Good), Red if UP (Bad)
            else:
                price_change = 0
                delta_color = "off"

            # 5. DISPLAY METRICS (Columns)
            col1, col2, col3 = st.columns([1, 3, 1])

            with col1:
                st.metric(
                    label="Current Price",
                    value=f"${latest_price:,.2f}",
                    delta=f"{price_change:,.2f}",
                    delta_color=delta_color
                )

                # Show Lowest Price Ever
                min_price = df["Price"].min()
                if latest_price == min_price:
                    st.caption("🔥 Lowest Price Ever!")
                else:
                    st.caption(f"Low: ${min_price:,.2f}")

            # 6. INTERACTIVE GRAPH (Plotly)
            with col2:
                fig = px.line(
                    df,
                    x="Date",
                    y="Price",
                    markers=True,
                    title=None
                )
                # Customize the graph style
                fig.update_layout(
                    xaxis_title=None,
                    yaxis_title=None,
                    margin=dict(l=0, r=0, t=0, b=0),
                    height=200,
                    hovermode="x unified"  # Shows tooltip nicely
                )
                fig.update_traces(line_color='#FF9900', line_width=3)  # Amazon Orange
                st.plotly_chart(fig, use_container_width=True)

            # 7. Raw Data & Link
            with col3:
                st.write("**Quick Actions**")
                st.link_button("View on Amazon ↗", url)
                with st.popover("See Raw Data"):
                    st.dataframe(df.sort_values("Date", ascending=False), hide_index=True)