import streamlit as st
import requests
from bs4 import BeautifulSoup

st.title("Headline Grabber")

url = st.text_input("Enter a website URL (e.g., https://nytimes.com):")

if url:
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Grab all headlines (h1, h2, h3)
        headlines = []
        for tag in ['h1', 'h2', 'h3']:
            headlines.extend([h.get_text(strip=True) for h in soup.find_all(tag)])

        if headlines:
            st.subheader(f"Headlines found on {url}:")
            for headline in headlines:
                st.write("-", headline)
        else:
            st.warning("No headlines found on this page.")
    except Exception as e:
        st.error(f"Failed to fetch headlines: {e}")
