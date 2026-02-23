# Simple RAG COREP Project

## Overview

This project implements a Retrieval-Augmented Generation (RAG) pipeline designed to process COREP (Common Reporting (ITS) technical standards) financial data. The system leverages a vector database to retrieve relevant information from source documents and uses a language model to generate intelligent responses and populate structured financial templates.

## Features

- **Document Processing**: Efficiently ingest and process text and Excel-based financial documents
- **Vector Embeddings**: Create and manage a FAISS-based vector store for semantic search
- **RAG Pipeline**: Retrieve relevant context from documents and augment language model responses
- **Template Automation**: Automatically populate Excel financial templates with generated data
- **Modular Architecture**: Clean separation of concerns with specialized modules for each component

## Project Structure

| Module | Purpose |
|--------|---------|
| `config.py` | API key management and configuration setup |
| `data_loader.py` | Load and process text and Excel data files |
| `vectorstore.py` | Create and manage FAISS vector store for semantic search |
| `prompt.py` | Define prompt templates for the language model |
| `rag_chain.py` | Orchestrate the RAG pipeline and retrieval logic |
| `display.py` | Format and display query results |
| `excel_writer.py` | Populate Excel templates with generated outputs |
| `main.py` | Entry point; orchestrates the complete pipeline |

## Requirements

- Python 3.8 or higher
- OpenAI API key
- Required dependencies (see `requirements.txt`)

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Set your OpenAI API key as an environment variable:

```bash
export OPENAI_API_KEY="your-api-key-here"
```

Alternatively, you can add it directly in `config.py` (not recommended for production environments).

### 3. Prepare Data Files

Place the following files in the project root directory:

- `Own Funds.txt` - Source document containing financial information
- `Own Funds Instructions.txt` - Guidelines and instructions for data processing
- `Own funds template.xlsx` - Excel template to be populated with results

## Usage

### Quick Start

Run the complete pipeline:

```bash
python main.py
```

This will:
1. Load and process source documents
2. Create a vector store from the loaded data
3. Process queries using the RAG pipeline
4. Generate and populate the Excel template with results

### Workflow

The pipeline follows this sequence:

1. **Data Loading** (`data_loader.py`): Reads source documents
2. **Vectorization** (`vectorstore.py`): Creates embeddings and stores them
3. **Query Processing** (`rag_chain.py`): Retrieves relevant context
4. **Response Generation** (`prompt.py` & language model): Generates intelligent responses
5. **Output Generation** (`excel_writer.py`): Populates Excel template

## Configuration

Edit `config.py` to customize:

- API key and model selection
- Vector store parameters
- Prompt templates and LLM settings
- File paths and data sources

## Troubleshooting

- **API Key Error**: Ensure `OPENAI_API_KEY` is properly set in your environment
- **File Not Found**: Verify that all required data files are in the project root directory
- **Memory Issues**: For large datasets, consider processing documents in batches

## Notes

This project was converted from a Jupyter notebook to a modular Python application for better maintainability and production deployment.

## License

[Add your license information here]
