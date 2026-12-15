# AI Use and External Resources Disclosure

## 1. AI Tools Used

### 1.1 ChatGPT (OpenAI)

ChatGPT was used throughout the development of this project as a programming and research assistant.

Its contributions included:

- **Project Planning:** Helping brainstorm and refine the idea of transforming oral history interview transcripts into structured life stories.
- **Code Development:** Providing Python code examples and explanations, including text processing, file handling, JSON processing, and object-oriented programming.
- **Prompt Engineering:** Helping design and refine prompts for Qwen 3.5 4B to extract important life events from interview transcripts.
- **Debugging:** Helping identify programming errors and suggesting solutions during development.
- **Website Development:** Assisting with HTML and CSS code and improving the layout and visual presentation of the biography website.

The code and suggestions provided by ChatGPT were reviewed, tested, and adapted during the development process.

### 1.2 Ollama and Qwen 3.5 4B

Ollama was used to deploy and run Qwen 3.5 4B locally on my computer.

Qwen 3.5 4B was the main AI model integrated into the project's actual workflow.

It was used to:

- Analyze interview transcript text.
- Identify important life events from personal narratives.
- Extract information such as years, event titles, descriptions, and relevant quotations.
- Organize extracted information into structured JSON output.

The Python program communicates with the locally deployed model through Ollama's API:

`http://localhost:11434/api/generate`

The model runs locally rather than relying on a paid external AI API.

## 2. Other External Resources

### Ollama

Website: https://ollama.com/

Ollama was used as the local model deployment environment. It allows the project to run Qwen 3.5 4B locally and communicate with it through a local API.

### Qwen 3.5 4B

Model page: https://ollama.com/library/qwen3.5

Qwen 3.5 4B was used for AI-assisted analysis and extraction of life events from interview transcripts.

No external datasets or third-party AI APIs were integrated into the project's main processing workflow.

## 3. Human Contributions

The project concept, research motivation, and overall design were developed by the student.

The student was responsible for:

- Defining the project's focus on oral history and personal life narratives.
- Preparing and organizing the interview transcript files.
- Designing and adjusting prompts based on the desired extraction results.
- Writing, reviewing, and modifying the Python code with AI assistance.
- Organizing the extracted information and developing the final website.
- Testing the program and making decisions about its final presentation.

AI tools assisted with programming and text processing, but the project structure, research direction, and final decisions were determined by the student.

## 4. Disclosure Statement

This project combines traditional Python programming with locally deployed AI technology. All AI tools used during the development and execution of the project are disclosed above.
