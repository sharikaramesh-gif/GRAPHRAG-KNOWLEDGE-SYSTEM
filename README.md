# GRAPHRAG-KNOWLEDGE-SYSTEM
GRAPHRAG Prototype
## 1. Project Overview

GRAPHRAG KNOWLEDGE SYSTEM is a beginner-level application developed using Python and Streamlit.
It helps users upload PDF documents, extract text, identify important concepts, create a Knowledge Graph and retrieve relevant information based on user questions.

## 2. Problem Statement

Searching for specific information in lengthy PDF documents is difficult and time-consuming. Users may struggle to identify important concepts and understand the relationships between them.
Our project provides a simple solution by combining PDF text extraction, entity identification, Knowledge Graph visualization and question-based information retrieval.

## 3. Objectives

- Upload PDF documents.
- Extract text from PDF files.
- Identify important concepts.
- Create a Knowledge Graph.
- Visualize relationships between concepts.
- Retrieve relevant information based on questions.
- Display source document and page information.
- Identify when matching information is unavailable.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Web Application Interface |
| PyMuPDF | PDF Text Extraction |
| NetworkX | Knowledge Graph Creation |
| Matplotlib | Graph Visualization |
| Regular Expressions | Text Processing |

## 5. Main Features

### PDF Upload
Allows users to upload PDF documents.

### Text Extraction
Extracts text from uploaded PDF files using PyMuPDF.

### Entity Extraction
Identifies predefined concepts from the extracted text.

### Knowledge Graph Creation
Creates nodes and connections between concepts using NetworkX.

### Graph Visualization
Displays relationships between concepts using Matplotlib.

### Question-Based Retrieval
Retrieves relevant sentences based on user questions.

### Source Tracking
Displays the source document and page number of retrieved information.

### Knowledge Gap Detection
Displays a message when the system cannot find suitable matching information.

## 6. Working Methodology

1. User uploads a PDF document.
2. The system extracts text page by page.
3. Important concepts are identified.
4. A Knowledge Graph is created.
5. Graph relationships are visualized.
6. User enters a question.
7. The system searches for relevant sentences.
8. Matching information and source details are displayed.

## 7. Advantages

- Reduces manual document searching.
- Helps identify important concepts.
- Visualizes relationships between concepts.
- Supports question-based information retrieval.
- Provides source-page information.
- Offers a simple and user-friendly interface.

## 8. Limitations

- Uses predefined keywords for entity extraction.
- Uses basic word matching for question retrieval.
- Graph connections represent concept co-occurrence.
- Does not currently implement LLM-based answer generation.
- OCR for scanned documents is not included.

## 9. Future Enhancements

- Advanced NLP-based entity extraction.
- Semantic search using embeddings.
- Large Language Model integration.
- Improved interactive graph visualization.
- OCR support for scanned documents.
- Advanced answer verification.

## 10. Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```
## 11. Run the Application

```bash
streamlit run app.py
```.

## 12. Conclusion

GRAPHRAG KNOWLEDGE SYSTEM provides a simple approach to extracting, organizing, visualizing and retrieving information from PDF documents.
It combines document processing, entity identification, Knowledge Graph creation and question-based retrieval in one application.

**Domain:** Artificial Intelligence and Knowledge Graphs
