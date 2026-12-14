
import streamlit as st
import fitz
import networkx as nx
import matplotlib.pyplot as plt
import re

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="GRAPHRAG KNOWLEDGE SYSTEM",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 GRAPHRAG KNOWLEDGE SYSTEM")

st.write(
    "An AI-inspired document knowledge system "
    "using Knowledge Graphs and question retrieval."
)

st.divider()


# =====================================
# 2. KEYWORD DATABASE
# =====================================

KEYWORDS = [
    "Artificial Intelligence",
    "Machine Learning",
    "Deep Learning",
    "Natural Language Processing",
    "Knowledge Graph",
    "GraphRAG",
    "Retrieval Augmented Generation",
    "RAG",
    "Neural Network",
    "Data Science",
    "Computer Vision",
    "Python",
    "Database",
    "Big Data",
    "Cloud Computing"
]

STOPWORDS = {
    "what", "which", "when", "where", "who",
    "why", "how", "the", "is", "are", "was",
    "were", "a", "an", "and", "or", "of",
    "in", "on", "to", "for", "with", "explain",
    "tell", "about", "describe", "give", "me"
}


# =====================================
# 3. PDF TEXT EXTRACTION
# =====================================

def extract_pdf_data(uploaded_files):

    documents = []
    sentences = []

    for uploaded_file in uploaded_files:

        pdf = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        for page_index, page in enumerate(pdf):

            text = page.get_text()

            documents.append({
                "filename": uploaded_file.name,
                "page": page_index + 1,
                "text": text
            })

            page_sentences = re.split(
                r'(?<=[.!?])\s+',
                text
            )

            for sentence in page_sentences:

                sentence = sentence.strip()

                if len(sentence) > 20:

                    sentences.append({
                        "filename": uploaded_file.name,
                        "page": page_index + 1,
                        "text": sentence
                    })

        pdf.close()

    return documents, sentences


# =====================================
# 4. ENTITY EXTRACTION
# =====================================

def extract_entities(text):

    found_entities = []

    for keyword in KEYWORDS:

        if re.search(
            re.escape(keyword),
            text,
            re.IGNORECASE
        ):

            found_entities.append(keyword)

    return found_entities


# =====================================
# 5. KNOWLEDGE GRAPH CREATION
# =====================================

def create_knowledge_graph(sentences):

    graph = nx.Graph()

    for record in sentences:

        entities = extract_entities(
            record["text"]
        )

        for entity in entities:
            graph.add_node(entity)

        for i in range(len(entities)):

            for j in range(i + 1, len(entities)):

                graph.add_edge(
                    entities[i],
                    entities[j]
                )

    return graph


# =====================================
# 6. QUESTION RETRIEVAL
# =====================================

def retrieve_answer(question, sentences):

    question_words = {
        word.lower()
        for word in re.findall(r'\w+', question)
        if word.lower() not in STOPWORDS
    }

    if not question_words:
        return []

    results = []

    for record in sentences:

        sentence_words = {
            word.lower()
            for word in re.findall(
                r'\w+',
                record["text"]
            )
        }

        matching_words = (
            question_words.intersection(sentence_words)
        )

        if matching_words:

            score = (
                len(matching_words) /
                len(question_words)
            )

            results.append({
                "filename": record["filename"],
                "page": record["page"],
                "text": record["text"],
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:3]


# =====================================
# 7. SIDEBAR
# =====================================

st.sidebar.title("Project Information")

st.sidebar.info(
    "Beginner-Level GraphRAG-Inspired Prototype"
)

st.sidebar.write("Technologies Used")

st.sidebar.write("""
- Python
- Streamlit
- PyMuPDF
- NetworkX
- Matplotlib
""")


# =====================================
# 8. PDF UPLOAD
# =====================================

st.header("1. Upload PDF Documents")

uploaded_files = st.file_uploader(
    "Upload one or more PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


if uploaded_files:

    try:

        documents, sentences = extract_pdf_data(
            uploaded_files
        )

        full_text = " ".join(
            item["text"] for item in documents
        )

        st.success(
            "PDF documents processed successfully!"
        )

        # =================================
        # 9. DOCUMENT INFORMATION
        # =================================

        st.header("2. Document Information")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Uploaded PDFs",
            len(uploaded_files)
        )

        col2.metric(
            "Total Pages",
            len(documents)
        )

        col3.metric(
            "Extracted Characters",
            len(full_text)
        )

        # =================================
        # 10. EXTRACTED TEXT
        # =================================

        with st.expander("View Extracted Text"):

            for item in documents:

                st.subheader(
                    f'{item["filename"]} - Page {item["page"]}'
                )

                st.write(item["text"])

        # =================================
        # 11. ENTITY EXTRACTION
        # =================================

        st.header("3. Entity Extraction")

        entities = extract_entities(full_text)

        if entities:

            st.write("Detected Entities:")

            st.write(", ".join(entities))

            st.metric(
                "Total Unique Entities",
                len(entities)
            )

        else:

            st.warning(
                "No predefined entities detected. "
                "Try an AI-related PDF."
            )

        # =================================
        # 12. KNOWLEDGE GRAPH
        # =================================

        st.header("4. Interactive Knowledge Graph")

        graph = create_knowledge_graph(sentences)

        if graph.number_of_nodes() > 0:

            col1, col2 = st.columns(2)

            col1.metric(
                "Graph Nodes",
                graph.number_of_nodes()
            )

            col2.metric(
                "Graph Connections",
                graph.number_of_edges()
            )

            selected_entity = st.selectbox(
                "Select an entity to explore:",
                list(graph.nodes()),
                key="graph_entity"
            )

            related_entities = list(
                graph.neighbors(selected_entity)
            )

            st.subheader("Related Concepts")

            if related_entities:

                st.write(
                    ", ".join(related_entities)
                )

            else:

                st.info(
                    "No connected concepts found."
                )

            fig, ax = plt.subplots(
                figsize=(10, 7)
            )

            positions = nx.spring_layout(
                graph,
                seed=42
            )

            node_colors = []

            for node in graph.nodes():

                if node == selected_entity:
                    node_colors.append("orange")

                elif node in related_entities:
                    node_colors.append("lightgreen")

                else:
                    node_colors.append("skyblue")

            nx.draw(
                graph,
                positions,
                with_labels=True,
                node_color=node_colors,
                node_size=2300,
                font_size=9,
                edge_color="gray",
                ax=ax
            )

            st.pyplot(fig)

            plt.close(fig)

        else:

            st.warning(
                "No graph entities found."
            )

        # =================================
        # 13. QUESTION ANSWERING
        # =================================

        st.header("5. Ask Questions")

        question = st.text_input(
            "Enter your question:",
            placeholder="Example: What is Machine Learning?"
        )

        if st.button("Search Knowledge"):

            if question.strip():

                answers = retrieve_answer(
                    question,
                    sentences
                )

                if answers and answers[0]["score"] >= 0.30:

                    st.subheader(
                        "Retrieved Information"
                    )

                    for index, answer in enumerate(
                        answers,
                        start=1
                    ):

                        st.markdown(
                            f"**Result {index}**"
                        )

                        st.write(
                            answer["text"]
                        )

                        st.caption(
                            f'Source: {answer["filename"]} | '
                            f'Page: {answer["page"]} | '
                            f'Match score: {answer["score"]:.2f}'
                        )

                        st.divider()

                else:

                    st.warning(
                        "Knowledge Gap Detected!"
                    )

                    st.info(
                        "The uploaded documents do not "
                        "contain enough matching information "
                        "to answer this question."
                    )

            else:

                st.warning(
                    "Please enter a question."
                )

        # =================================
        # 14. RELATED GRAPH ENTITIES
        # =================================

        st.header("6. Related Graph Entities")

        if graph.number_of_nodes() > 0:

            for entity in graph.nodes():

                with st.expander(entity):

                    related = list(
                        graph.neighbors(entity)
                    )

                    if related:

                        st.write(
                            "Related concepts:",
                            ", ".join(related)
                        )

                    else:

                        st.write(
                            "No related concepts."
                        )

        # =================================
        # 15. FOOTER
        # =================================

        st.divider()

        st.caption(
            "GRAPHRAG KNOWLEDGE SYSTEM | "
            "Beginner-Level Academic Prototype"
        )

    except Exception as error:

        st.error(
            f"An error occurred: {error}"
        )

else:

    st.info(
        "Please upload PDF documents to begin."
    )
