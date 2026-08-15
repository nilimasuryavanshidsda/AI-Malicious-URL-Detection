import streamlit as st
import joblib
from urllib.parse import urlparse

# Load trained model
model = joblib.load("model/url_model.pkl")

# Trusted Domains
trusted_domains = [
    "google.com", "bing.com", "yahoo.com", "duckduckgo.com",
    "gmail.com", "outlook.com",
    "facebook.com", "instagram.com", "x.com", "twitter.com", "linkedin.com", "reddit.com",
    "whatsapp.com", "web.whatsapp.com", "telegram.org", "discord.com",
    "youtube.com", "netflix.com", "spotify.com",
    "amazon.com", "flipkart.com", "myntra.com", "meesho.com",
    "apple.com", "microsoft.com", "openai.com", "github.com", "gitlab.com", "cloudflare.com",
    "adobe.com", "oracle.com", "intel.com", "nvidia.com", "amd.com",
    "python.org", "kaggle.com", "stackoverflow.com", "geeksforgeeks.org", "w3schools.com",
    "tutorialspoint.com", "javatpoint.com",
    "itvedant.com", "wingz.itvedant.com", "coursera.org", "udemy.com", "edx.org",
    "mu.ac.in", "mumbaiuniversity.ac.in",
    "onlinesbi.sbi", "hdfcbank.com", "icicibank.com", "axisbank.com", "kotak.com",
    "india.gov.in", "uidai.gov.in", "incometax.gov.in", "passportindia.gov.in",
    "bbc.com", "ndtv.com", "timesofindia.indiatimes.com",
    "wikipedia.org", "canva.com", "figma.com"
]

st.set_page_config(
    page_title="Phishing URL Detection",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Phishing URL Detection System")
st.write("Check whether a website URL is Safe, Phishing, Malware or Defacement.")

url_input = st.text_input("Enter Website URL", placeholder="https://example.com")

if st.button("Check Website"):
    if url_input.strip() == "":
        st.warning("Please enter a URL.")
        st.stop()

    # Add https:// automatically
    url = url_input.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    # Validate URL
    parsed = urlparse(url)
    if not parsed.netloc:
        st.error("❌ Invalid URL. Please enter a valid website address.")
        st.stop()

    # Extract domain
    domain = parsed.netloc.lower().split(":")[0]
    if domain.startswith("www."):
        domain = domain[4:]

    st.write(f"🌐 **Domain:** `{domain}`")

    # Trusted Domain Check
    is_trusted = any(
        domain == td or domain.endswith("." + td)
        for td in trusted_domains
    )

    if is_trusted:
        prediction = "benign"
        probability = 99.99
        st.success("✅ Safe Website (Trusted Domain)")
    else:
        prediction = model.predict([url])[0]
        probability = model.predict_proba([url]).max() * 100

        if prediction == "benign":
            st.success("✅ Safe Website")
        elif prediction == "phishing":
            st.error("🎣 Phishing Website")
        elif prediction == "malware":
            st.error("🦠 Malware Website")
        elif prediction == "defacement":
            st.warning("🛠️ Defacement Website")
        else:
            st.warning("⚠️ Unknown Prediction")

    st.write(f"### Confidence: {probability:.2f}%")

    # Open real website only when the URL is classified as safe.
    # target="_blank" opens the URL in a new browser tab.
    if prediction == "benign":
        st.markdown("### 🌐 Website Access")
        st.info("This URL is classified as safe. You can open the website in a new browser tab.")
        st.markdown(
            f'''<a href="{url}" target="_blank" rel="noopener noreferrer">
                <button style="
                    background-color:#0f766e;
                    color:white;
                    border:none;
                    padding:0.65rem 1.2rem;
                    border-radius:0.5rem;
                    font-size:16px;
                    cursor:pointer;
                ">🌐 Open Website</button>
            </a>''',
            unsafe_allow_html=True
        )
    else:
        st.warning("🔒 Website access is disabled because this URL was not classified as safe.")
