# Replication Instructions

## 1. Tested Environment

The project was developed and tested on:

- Operating System: macOS
- Hardware: Apple M4, 16 GB Unified Memory
- Programming Language: Python 3
- Ollama Version: 0.40.17
- AI Model: Qwen 3.5 4B (`qwen3.5:4b`)

## 2. Required Software and Dependencies

The following software is required:

- Python 3: https://www.python.org/downloads/
- Ollama: https://ollama.com/download
- Qwen 3.5 4B: https://ollama.com/library/qwen3.5

The project uses Python standard libraries, including `urllib` and `json`, to process files and communicate with the local AI model.

## 3. Installation Instructions

**Step 1: Download the project**

Clone the GitHub repository or download it as a ZIP file.

**Step 2: Install Python and Ollama**

Install Python 3 and Ollama using the links above.

Check the installations:

```bash
python3 --version
ollama --version
```

**Step 3: Download the AI model**

Open Terminal and run:

```bash
ollama pull qwen3.5:4b
```

Check that the model is installed:

```bash
ollama list
```

**Step 4: Start Ollama**

Open the Ollama application and make sure its local service is running.

The project uses Ollama's local API:

`http://localhost:11434/api/generate`

No external API key is required.

## 4. Input Data

The project uses interview transcripts in TXT format and corresponding images.

Place the files in the designated project folders and keep their original filenames and folder structure.

The Qwen model weights are downloaded separately through Ollama and are not included in the GitHub repository.

## 5. How to Run the Project

1. Open the project folder in VS Code or Terminal.
2. Make sure Ollama is running.
3. Execute:

```bash
python3 main.py
```

4. Wait for the program to process the interview transcripts and generate the results.

## 6. Expected Outputs

After successful execution, the program should:

- Read and clean the interview transcripts.
- Use Qwen 3.5 4B to identify important life events.
- Save the extracted information in JSON format.
- Generate an HTML biography website.

The generated website can be opened in a web browser to view the interviewee's life story and visual timeline.

A successful run should produce structured JSON data and a readable HTML biography website.