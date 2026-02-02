import streamlit as st
import pandas as pd
import requests
import altair as alt

# Set page title
st.set_page_config(page_title="Researcher Profile and STEM Data Explorer", layout="wide")

# Sidebar Menu
st.sidebar.title("Navigation")
menu = st.sidebar.radio(
    "Go to:",
    ["Profile", "Skills", "Paper", "Contact"],  # renamed from Honours Paper to Paper
)

# Sections based on menu selection
if menu == "Profile":
    st.title("Nthabeleng Mahlale – Research & Data Explorer")
    st.sidebar.header("Profile Options")

    # Basic information
    name = "Nthabeleng Mahlale"
    degree = "BSc in Honours Risk Analysis"
    institution = "University of Free State"

    # Display profile info
    st.write(f"**Name:** {name}")
    st.write(f"**Degree:** {degree}")
    st.write(f"**Institution:** {institution}")

    # Cheesy introduction
    st.write("*Turning data into insights and curiosity into action – one spreadsheet at a time!*")

    # Wide image
    st.image(
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS3b8PuGmHq9Ul-r-L7GruenxddEOiavMo2iQ&s",
        caption="University of Free State",
        use_column_width=True
    )

elif menu == "Skills":
    st.title("Skills & Expertise")
    st.write("""
Here are some skills that match my background in Actuarial Science, Risk Analysis, and Data:

- **Statistical Analysis:** Interpreting data and identifying trends  
- **Financial Modeling:** Building models for risk and investments  
- **Risk Assessment & Management:** Evaluating potential risks and solutions  
- **Python & R Programming:** Data analysis, visualization, and automation  
- **Excel & SQL:** Organizing and querying large datasets  
- **Data Visualization:** Presenting insights through charts and dashboards  
- **Problem-Solving & Analytical Thinking:** Applying logic to complex scenarios
    """)

elif menu == "Paper":
    st.title("Fitting Numerous Distributions to Quantify the Risk of the Top 3 Cryptocurrencies")
    st.warning("Note: This paper is part of my Honours year research and is **not yet published**.")

    st.write("""
During my Honours year, we conducted research on **cryptocurrency risk analysis**, 
exploring market behavior, volatility, and correlations of major cryptocurrencies like Bitcoin, Ethereum, and Binance Coin. 
The study combines **statistical analysis, financial modeling, and data visualization** to provide actionable insights.  

The market cap of all cryptocurrencies is greater than the 
South African GDP and all African countries combined.
    """)

    st.write("The following are the cryptocurrencies we worked on and their live prices:")

    # Top 3 cryptocurrencies with live plots
    top_cryptos = {
        "Bitcoin (BTC)": "bitcoin",
        "Ethereum (ETH)": "ethereum",
        "Binance Coin (BNB)": "binancecoin"
    }

    for crypto_name, crypto_id in top_cryptos.items():
        st.subheader(crypto_name)

        # Fetch 30 days of price history from CoinGecko API
        url = f"https://api.coingecko.com/api/v3/coins/{crypto_id}/market_chart"
        params = {"vs_currency": "usd", "days": "30"}
        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()
            prices = data["prices"]
            df = pd.DataFrame(prices, columns=["timestamp", "price"])
            df["date"] = pd.to_datetime(df["timestamp"], unit="ms")

            chart = alt.Chart(df).mark_line().encode(
                x="date:T",
                y="price:Q"
            ).properties(
                width=700,
                height=300,
                title=f"{crypto_name} — Last 30 Days (USD)"
            )
            st.altair_chart(chart, use_container_width=True)
        else:
            st.write("Could not fetch live data. Try again later.")

    st.info("Prices from the CoinGecko API (updated automatically).")

elif menu == "Contact":
    st.header("Contact Information")
    email = "nthabelengmahlale@gmail.com"
    linkedin = "www.linkedin.com/in/nthabelengmahlale"
    st.write(f"You can reach me at {email}.")
    st.write(f"Always happy to connect at {linkedin}.")
    st.write("Feel free to connect via LinkedIn or email for collaborations!")
