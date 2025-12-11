# Local RAG with Ollama

This is a Retrieval-Augmented Generation (RAG) application that uses a local Ollama instance (Phi3 model) to answer questions based on your own data.

## Prerequisites

1.  **Install Ollama**: [Download Ollama](https://ollama.com/)
2.  **Pull Required Models**:
    ```bash
    ollama pull phi3
    ollama pull nomic-embed-text
    ```
3.  **Python 3.10+**

## Setup

1.  **Create and Activate Virtual Environment**:
    ```bash
    python -m venv .venv
    # Windows
    .\.venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Querying Data

To ask a question based on your current database:

```bash
python query_data.py "Your question here"
```

## Adding New Data

Follow these steps to update the knowledge base with new documents (e.g., PDFs).

### 1. Add Files
Place your new PDF files into the `data/` directory.

> **Note**: You can remove existing files from `data/` if you no longer want them in your knowledge base.

### 2. Reset and Repopulate Database
Run the following command to clear the old database and ingest the new files from the `data/` folder:

```bash
python populate_database.py --reset
```

### 3. Update Verification Tests
If your data has changed significantly, the old tests in `test_rag.py` may fail or become irrelevant.

1.  Open `test_rag.py`.
2.  Update the test functions to ask questions relevant to your new data.
    ```python
    def test_new_data_scenario():
        assert query_and_validate(
            question="Question about your new data?",
            expected_response="Expected fact-based answer",
        )
    ```

### 4. Verify Functionality
Run the tests to ensure the system is correctly retrieving and answering from the new data:

```bash
pytest test_rag.py
```
