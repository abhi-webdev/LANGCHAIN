from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Research Paper Assistant",
    page_icon="📄",
    layout="wide",
)

# Cache the model so it isn't re-initialized on every button click
@st.cache_resource
def get_model():
    return ChatOpenAI(model="gpt-6-luna")

model = get_model()

# Clean prompt template
prompt_template = PromptTemplate.from_template(
    """
Please summarize the research paper titled "{paper_input}" with the following specifications:
- Explanation Style: {style_input}
- Explanation Length: {length_input}

Requirements:
1. Include relevant mathematical details or code snippets if requested by the style.
2. Explain the core problem, architecture/methodology, and key takeaways clearly.
3. Use proper Markdown formatting (headings, bullet points, and bold text where helpful).
4. If you are uncertain about any specific detail, state it clearly rather than guessing.
"""
)

# Header
st.title("📄 Research Paper Assistant")
st.caption("Select a foundational AI paper, choose your preferred style and length, and get a structured breakdown.")
st.divider()

# Input controls in clean columns
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    paper_input = st.selectbox(
        "Research Paper",
        [
            "Select...",
            "Attention Is All You Need",
            "BERT: Pre-training of Deep Bidirectional Transformers",
            "GPT-3: Language Models are Few-Shot Learners",
            "Diffusion Models Beat GANs on Image Synthesis",
        ],
    )

with col2:
    style_input = st.selectbox(
        "Explanation Style",
        ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"],
    )

with col3:
    length_input = st.selectbox(
        "Explanation Length",
        [
            "Short (1-2 paragraphs)",
            "Medium (3-5 paragraphs)",
            "Long (detailed explanation)",
        ],
    )

# Primary action button
generate_btn = st.button("✨ Generate Summary", type="primary", use_container_width=True)

# Output section
if generate_btn:
    if paper_input == "Select...":
        st.warning("Please select a research paper before clicking Generate Summary.")
    else:
        prompt = prompt_template.invoke(
            {
                "paper_input": paper_input,
                "style_input": style_input,
                "length_input": length_input,
            }
        )

        with st.spinner(f"Analyzing '{paper_input}'..."):
            try:
                result = model.invoke(prompt)

                st.divider()
                st.subheader(f"{paper_input}")
                st.caption(f"Style: **{style_input}**  |  Length: **{length_input}**")

                with st.container(border=True):
                    st.markdown(result.content)

                # Handy download button for notes
                st.download_button(
                    label="⬇️ Download Summary (.md)",
                    data=result.content,
                    file_name=f"{paper_input.lower().replace(' ', '_').replace(':', '')}.md",
                    mime="text/markdown",
                )
            except Exception as e:
                st.error(f"Something went wrong while calling the model: {e}")