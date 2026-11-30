import streamlit as st
import requests
import urllib.parse

st.set_page_config(page_title="Language Translation Tool - CodeAlpha")
st.title("🌍 Language Translation Tool")
st.write("CodeAlpha AI Internship - Task 1")

langs = {
    'English': 'en', 'Telugu': 'te', 'Hindi': 'hi', 'Tamil': 'ta',
    'Spanish': 'es', 'French': 'fr', 'German': 'de', 'Japanese': 'ja',
    'Korean': 'ko', 'Chinese': 'zh-CN'
}

common = {
    "i am fine": {"te": "Nenu bagunnanu", "hi": "Main theek hoon", "ta": "Naan nalla irukken"},
    "how are you": {"te": "Nuvvu ela unnavu?", "hi": "Tum kaise ho?", "ta": "Neenga eppadi irukkinga?"},
    "thank you": {"te": "Dhanyavadalu", "hi": "Dhanyavaad", "ta": "Nandri"},
    "good morning": {"te": "Shubhodayam", "hi": "Suprabhat", "ta": "Kaalai Vanakkam"},
}

text = st.text_area("Enter Text:", placeholder="Example: I am fine")
col1, col2 = st.columns(2)
with col1:
    src = st.selectbox("From", list(langs.keys()), index=0)
with col2:
    tgt = st.selectbox("To", list(langs.keys()), index=1)

def translate_text(text, src_lang, tgt_lang):
    low = text.lower().strip()
    if low in common and tgt_lang in common[low]:
        return common[low][tgt_lang]
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={src_lang}&tl={tgt_lang}&dt=t&q={urllib.parse.quote(text)}"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers, timeout=10)
    data = res.json()
    return "".join([item[0] for item in data[0]])

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter text")
    else:
        try:
            result = translate_text(text, langs[src], langs[tgt])
            st.success("Translated Text:")
            st.write(result)
            st.code(result)
        except Exception as e:
            st.error("Try again")

st.markdown("---")
st.caption("Made by C. Sindhu | CodeAlpha AI Intern")
