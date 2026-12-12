from source.document_loader import load_document
documents = load_document("data/sample.txt")
print("Total Documents:", len(documents))
print("\nExtracted Text:")
print(documents[0].page_content)
print("\nMetadata:")
print(documents[0].metadata)
