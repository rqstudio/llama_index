# LlamaIndex — Easy-to-Understand Guide / Panduan yang Mudah Dipahami

## English

### What is LlamaIndex?

LlamaIndex is an open-source framework for building applications powered by large language models (LLMs) over your own data. Instead of relying only on what a model already knows, you connect your documents, PDFs, or databases, index them, and let the application retrieve the most relevant parts before the model writes an answer. This pattern is commonly called retrieval-augmented generation (RAG), and it fits use cases such as document chatbots and intelligent search.

### Install

```bash
pip install llama-index
```

You also need to configure an LLM and an embedding model. By default, LlamaIndex examples use OpenAI, so set your API key first (or configure another provider supported by LlamaIndex):

```bash
export OPENAI_API_KEY="your-api-key"
```

### Ask questions over a folder of documents

Put your files (for example `.txt`, `.md`, or `.pdf`) in a `data` folder, then run:

```python
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

documents = SimpleDirectoryReader("data").load_data()
index = VectorStoreIndex.from_documents(documents)

query_engine = index.as_query_engine()
response = query_engine.query("What is this document about?")
print(response)
```

### Good to know

- The index is what makes your data searchable; keep it up to date when the source documents change.
- Answer quality depends on the documents, the embedding model, and the LLM you choose.
- Check your provider's pricing and data policy before sending sensitive documents to a hosted model.

### Added tool in this repository

`tools/rag_folder_report.py` scans a folder and reports which files are ready to be loaded as RAG source documents, grouped by file type, with counts and total size. It only lists files; it does not index or upload anything.

```bash
python tools/rag_folder_report.py data
```

---

## Bahasa Indonesia

### Apa itu LlamaIndex?

LlamaIndex adalah framework open source untuk membangun aplikasi berbasis model bahasa besar (LLM) yang bekerja dengan data Anda sendiri. Aplikasi tidak hanya mengandalkan pengetahuan model, tetapi menghubungkan dokumen, PDF, atau basis data Anda, membuat indeksnya, lalu mengambil bagian yang paling relevan sebelum model menyusun jawaban. Pola ini dikenal sebagai retrieval-augmented generation (RAG), dan cocok untuk chatbot dokumen serta pencarian cerdas.

### Instalasi

```bash
pip install llama-index
```

Anda juga perlu mengatur LLM dan model embedding. Contoh bawaan LlamaIndex memakai OpenAI, jadi atur API key terlebih dahulu (atau atur penyedia lain yang didukung LlamaIndex):

```bash
export OPENAI_API_KEY="api-key-anda"
```

### Bertanya berdasarkan folder dokumen

Letakkan file Anda (misalnya `.txt`, `.md`, atau `.pdf`) di folder `data`, lalu jalankan:

```python
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

documents = SimpleDirectoryReader("data").load_data()
index = VectorStoreIndex.from_documents(documents)

query_engine = index.as_query_engine()
response = query_engine.query("Dokumen ini membahas apa?")
print(response)
```

### Perlu diketahui

- Indeks membuat data Anda bisa dicari; perbarui indeks bila dokumen sumber berubah.
- Kualitas jawaban bergantung pada dokumen, model embedding, dan LLM yang dipilih.
- Periksa harga dan kebijakan data penyedia sebelum mengirim dokumen sensitif ke model yang di-hosting.

### Alat tambahan di repositori ini

`tools/rag_folder_report.py` memindai folder dan melaporkan file yang siap dimuat sebagai dokumen sumber RAG, dikelompokkan per jenis file, beserta jumlah dan total ukurannya. Alat ini hanya membuat daftar; tidak mengindeks atau mengunggah apa pun.

```bash
python tools/rag_folder_report.py data
```
