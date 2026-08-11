from main import Summary,chain
import streamlit as st
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2",
    temperature=0.9
)

st.set_page_config(
page_title="AI Text Summarizer",
page_icon="📝",
layout="wide"
)

st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    color: #4CAF50;
}

.subtitle {
    text-align: center;
    color: #888;
    font-size: 18px;
    margin-bottom: 30px;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #1e1e1e;
    border: 1px solid #333;
    margin-bottom: 20px;
}

.key-point {
    padding: 8px;
    margin: 5px 0;
    border-radius: 6px;
    background-color: #292929;
}

</style>
""", unsafe_allow_html=True)


# Header

st.markdown(
    '<div class="main-title">📝 AI Text Summarizer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'LangChain + Ollama + Llama 3.2 + Pydantic'
    '</div>',
    unsafe_allow_html=True
)


# Input Section

st.subheader("📄 Enter Your Text")

text = st.text_area(
    "Paste your text below",
    height=300,
    width="stretch",
    placeholder="Enter or paste the text you want to summarize...",
    label_visibility="collapsed"
)


# Summarize Button

if st.button("🚀 Generate Summary", use_container_width=True):

    if not text.strip():

        st.warning("⚠️ Please enter some text first.")

    else:

        with st.spinner("🤖 Ollama is analyzing your text..."):

            try:

                result = chain.invoke({
                    "input": text
                })

                st.session_state["summary"] = result

            except Exception as e:

                st.error("❌ Error while generating summary.")

                st.code(str(e))


# Display Results

if "summary" in st.session_state:

    result = st.session_state["summary"]

    st.divider()

    # Summary
    st.subheader("📌 Summary")

    st.markdown(
        f"""
        <div class="result-box">
        {result.summary}
        </div>
        """,
        unsafe_allow_html=True
    )

    # Key Points
    st.subheader("🔑 Key Points")

    for point in result.key_points:

        st.markdown(
            f"""
            <div class="key-point">
            • {point}
            </div>
            """,
            unsafe_allow_html=True
        )

    # Conclusion
    st.subheader("🎯 Conclusion")

    st.markdown(
        f"""
        <div class="result-box">
        {result.conclusion}
        </div>
        """,
        unsafe_allow_html=True
    )

    # Statistics
    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Original Characters",
            len(text)
        )

    with col2:
        st.metric(
            "Key Points",
            len(result.key_points)
        )


# Sidebar

with st.sidebar:

    st.title("⚙️ Settings")

    st.success("🟢 Ollama")

    st.info("Model: llama3.2")

    st.markdown("---")

    st.markdown("### 🛠️ Technology")

    st.write("• LangChain")
    st.write("• Ollama")
    st.write("• Llama 3.2")
    st.write("• Pydantic")
    st.write("• Streamlit")

    st.markdown("---")

    st.caption("AI Text Summarizer")