import streamlit as st

st.set_page_config(
    page_title="Research Assistant AI",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)


if "uploaded_documents" not in st.session_state:
    st.session_state.uploaded_documents = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "active_page" not in st.session_state:
    st.session_state.active_page = "Chat"


st.markdown(
    """
    <style>
        .stApp {
            background-color: #0e1117;
            color: #e6e6e6;
        }

        [data-testid="stSidebar"] {
            background-color: #151922;
            border-right: 1px solid #292f3a;
        }

        .main-title {
            font-size: 30px;
            font-weight: 700;
            color: #f1f3f5;
            margin-bottom: 5px;
        }

        .subtitle {
            color: #9299a5;
            font-size: 14px;
            margin-bottom: 25px;
        }

        .section-title {
            font-size: 19px;
            font-weight: 600;
            margin-bottom: 12px;
            color: #f1f3f5;
        }

        .document-card {
            background-color: #181e29;
            border: 1px solid #2b3341;
            border-radius: 10px;
            padding: 16px;
            margin-bottom: 12px;
        }

        .document-name {
            font-size: 14px;
            font-weight: 600;
            color: #e6eaf0;
        }

        .document-info {
            font-size: 12px;
            color: #9299a5;
            margin-top: 5px;
        }

        .stButton > button {
            border-radius: 7px;
            border: 1px solid #343c4b;
            background-color: #202735;
            color: #e6e6e6;
        }

        .stButton > button:hover {
            border-color: #7187b7;
            color: white;
        }

        div[data-testid="stFileUploader"] {
            background-color: #181e29;
            border-radius: 10px;
            padding: 12px;
        }

        .stChatMessage {
            background-color: #181e29;
            border-radius: 10px;
        }

        hr {
            border-color: #292f3a;
        }
    </style>
    """,
    unsafe_allow_html=True
)

with st.sidebar:

    st.markdown("## Research Assistant AI")

    st.caption("Local AI-powered research workspace")

    st.divider()

    st.markdown("### Workspace")

    pages = [
        "Chat",
        "Document Library",
        "Research Insights",
        "Compare Papers"
    ]

    for page in pages:
        if st.button(
            page,
            key=f"nav_{page}",
            use_container_width=True
        ):
            st.session_state.active_page = page
            st.rerun()

    st.divider()

    st.markdown("### Local AI")

    st.caption("Language Model: Qwen 2.5 3B")
    st.caption("Runtime: Ollama")
    st.caption("Vector Database: ChromaDB")

    st.divider()

    st.caption("Research Assistant AI | Version 1.0")


st.markdown(
    '<div class="main-title">Research Assistant AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Explore research papers, extract insights and ask questions '
    'using locally running AI.'
    '</div>',
    unsafe_allow_html=True
)


if st.session_state.active_page == "Chat":

    st.markdown("### Research Chat")

    st.caption(
        "Ask questions about your uploaded research papers."
    )

    uploaded_files = st.file_uploader(
        "Upload research papers",
        type=["pdf"],
        accept_multiple_files=True,
        key="chat_upload"
    )

    if uploaded_files:

        existing_names = {
            doc.name
            for doc in st.session_state.uploaded_documents
        }

        for file in uploaded_files:

            if file.name not in existing_names:

                st.session_state.uploaded_documents.append(file)

        st.success(
            f"{len(st.session_state.uploaded_documents)} document(s) "
            "available in your workspace."
        )

    st.divider()

    if not st.session_state.uploaded_documents:

        st.info(
            "Upload one or more research papers to start "
            "asking questions."
        )

    else:

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        user_input = st.chat_input(
            "Ask something about your research papers..."
        )

        if user_input:

            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": user_input
                }
            )

            with st.chat_message("user"):
                st.markdown(user_input)

            with st.chat_message("assistant"):
                st.write(
                    "The RAG pipeline has not been connected yet. "
                    "This functionality will be implemented in the "
                    "next development stage."
                )

            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": (
                        "The RAG pipeline has not been connected yet."
                    )
                }
            )



elif st.session_state.active_page == "Document Library":

    st.markdown("### Document Library")

    st.caption(
        "Manage the research papers available in your workspace."
    )

    uploaded_files = st.file_uploader(
        "Add research papers",
        type=["pdf"],
        accept_multiple_files=True,
        key="library_upload"
    )

    if uploaded_files:

        existing_names = {
            doc.name
            for doc in st.session_state.uploaded_documents
        }

        for file in uploaded_files:

            if file.name not in existing_names:

                st.session_state.uploaded_documents.append(file)

        st.rerun()

    st.divider()

    documents = st.session_state.uploaded_documents

    col1, col2 = st.columns(2)

    col1.metric("Total Documents", len(documents))
    col2.metric("Supported Format", "PDF")

    st.divider()

    if documents:

        for index, document in enumerate(documents):

            with st.container(border=True):

                col1, col2 = st.columns([5, 1])

                with col1:
                    st.markdown(f"**{document.name}**")
                    st.caption(
                        f"Size: {document.size / 1024:.2f} KB"
                    )

                with col2:
                    if st.button(
                        "Remove",
                        key=f"remove_{index}"
                    ):
                        st.session_state.uploaded_documents.pop(index)
                        st.rerun()

    else:

        st.info("No research papers have been uploaded yet.")


elif st.session_state.active_page == "Research Insights":

    st.markdown("### Research Insights")

    st.caption(
        "Extract summaries, methodologies and findings "
        "from your research papers."
    )

    if not st.session_state.uploaded_documents:

        st.info("Upload research papers to access research insights.")

    else:

        selected_document = st.selectbox(
            "Select a research paper",
            [
                document.name
                for document in st.session_state.uploaded_documents
            ]
        )

        insight_type = st.selectbox(
            "Select analysis type",
            [
                "Full Summary",
                "Research Methodology",
                "Key Findings",
                "Limitations",
                "Research Objectives"
            ]
        )

        if st.button("Generate Insights", use_container_width=True):

            st.info(
                "Document analysis will be connected "
                "to the RAG pipeline in a later stage."
            )


elif st.session_state.active_page == "Compare Papers":

    st.markdown("### Compare Research Papers")

    st.caption(
        "Compare methodologies, findings and research objectives "
        "across multiple publications."
    )

    documents = st.session_state.uploaded_documents

    if len(documents) < 2:

        st.info(
            "Upload at least two research papers "
            "to use the comparison feature."
        )

    else:

        document_names = [
            document.name
            for document in documents
        ]

        col1, col2 = st.columns(2)

        with col1:
            paper_one = st.selectbox(
                "First Paper",
                document_names,
                key="paper_one"
            )

        with col2:
            paper_two = st.selectbox(
                "Second Paper",
                document_names,
                index=1,
                key="paper_two"
            )

        if st.button("Compare Papers", use_container_width=True):

            if paper_one == paper_two:

                st.warning(
                    "Please select two different research papers."
                )

            else:

                st.info(
                    "Paper comparison will be implemented "
                    "after the RAG pipeline is complete."
                )

