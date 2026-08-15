import joblib
from urllib.parse import urlparse

# Load trained model
model = joblib.load("model/url_model.pkl")

print("=" * 50)
print("      Phishing URL Detection System")
print("=" * 50)

# Trusted Domains
trusted_domains = [
    # Search
    "google.com",
    "bing.com",
    "yahoo.com",
    "duckduckgo.com",

    # Email
    "gmail.com",
    "outlook.com",

    # Social Media
    "facebook.com",
    "instagram.com",
    "x.com",
    "twitter.com",
    "linkedin.com",
    "reddit.com",

    # Messaging
    "whatsapp.com",
    "web.whatsapp.com",
    "telegram.org",
    "discord.com",

    # Video
    "youtube.com",
    "netflix.com",
    "spotify.com",

    # Shopping
    "amazon.com",
    "flipkart.com",
    "myntra.com",
    "meesho.com",

    # Technology
    "apple.com",
    "microsoft.com",
    "openai.com",
    "github.com",
    "gitlab.com",
    "cloudflare.com",
    "adobe.com",
    "oracle.com",
    "intel.com",
    "nvidia.com",
    "amd.com",

    # Programming
    "python.org",
    "kaggle.com",
    "stackoverflow.com",
    "geeksforgeeks.org",
    "w3schools.com",
    "tutorialspoint.com",
    "javatpoint.com",

    # Education
    "itvedant.com",
    "wingz.itvedant.com",
    "coursera.org",
    "udemy.com",
    "edx.org",
    "mu.ac.in",
    "mumbaiuniversity.ac.in",

    # Banking
    "onlinesbi.sbi",
    "hdfcbank.com",
    "icicibank.com",
    "axisbank.com",
    "kotak.com",

    # Government
    "india.gov.in",
    "uidai.gov.in",
    "incometax.gov.in",
    "passportindia.gov.in",

    # News
    "bbc.com",
    "ndtv.com",
    "timesofindia.indiatimes.com",

    # Others
    "wikipedia.org",
    "canva.com",
    "figma.com"
]

while True:

    url = input("\nEnter URL (type 'exit' to quit): ").strip()

    if url.lower() == "exit":
        print("Program Closed.")
        break

    # Add https:// automatically
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    # Extract domain
    domain = urlparse(url).netloc.lower()

    # Remove www.
    if domain.startswith("www."):
        domain = domain[4:]

    # Trusted Domain Check
    if any(domain == td or domain.endswith("." + td) for td in trusted_domains):
        print("\n✅ Safe Website (Trusted Domain)")
        print("Confidence : 99.99%")
        continue

    # Machine Learning Prediction
    prediction = model.predict([url])[0]
    probability = model.predict_proba([url]).max() * 100

    print("\nResult")
    print("-" * 40)

    if prediction == "benign":
        print("✅ Safe Website")

    elif prediction == "phishing":
        print("🎣 Phishing Website")

    elif prediction == "malware":
        print("🦠 Malware Website")

    elif prediction == "defacement":
        print("🛠️ Defacement Website")

    else:
        print("Unknown Prediction")

    print(f"Confidence : {probability:.2f}%")