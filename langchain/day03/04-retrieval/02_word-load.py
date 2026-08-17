from langchain_community.document_loaders import UnstructuredWordDocumentLoader


def load_with_unstructured_word():
    """加载word文档"""
    file_path = r"D:\project\langchain\04-retrieval\assets\sample.docx"
    loader = UnstructuredWordDocumentLoader(
        file_path=file_path,
        mode="elements",
    )

    documents = loader.load()

    for doc in documents[100:130]:
        print(doc.page_content)


if __name__ == '__main__':
    load_with_unstructured_word()