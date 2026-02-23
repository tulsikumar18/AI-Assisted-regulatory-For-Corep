import config
from data_loader import load_documents
from vectorstore import create_vectorstore
from rag_chain import create_chain, query
from display import display_results
from excel_writer import populate_excel

# Load and process documents
chunks = load_documents()

# Create vector store
retriever = create_vectorstore(chunks)

# Create RAG chain
chain, retriever = create_chain(retriever)

# Query with scenario
my_scenario = """
Bank Beta has 'Paid up capital instruments' of £10,000,000.
However, the bank also has £1,500,000 in 'Goodwill' recorded on its balance sheet
from the purchase of a smaller firm last year.
"""

my_question = "How should the Goodwill be reported in the C 01.00 template, and does it affect our CET1 capital?"

result = query(chain, retriever, my_scenario, my_question)

# Display results
display_results(result)

# Populate Excel
populate_excel(result, "Own funds template.xlsx", "Populated_COREP_Template.xlsx")
