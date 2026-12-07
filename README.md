# 🧠 Multi-Agent AI Research System

## 📌 Project Overview

The **Multi-Agent AI Research System** is an AI-powered research automation application built using Python, LangChain, and Large Language Models (LLMs).

The system uses multiple specialized AI agents that collaborate to automate the research process. Instead of relying on a single LLM prompt, each agent performs a specific task, including web searching, extracting webpage content, generating structured research reports, and reviewing the generated output.

The application provides an interactive Streamlit interface where users can enter a research topic and receive a comprehensive AI-generated research report.

## 🎯 Key Features

- **Search Agent:** Searches the web to find relevant information and reliable sources.
- **Reader Agent:** Extracts and processes useful content from webpages.
- **Writer Chain:** Generates detailed and structured research reports.
- **Critic Chain:** Reviews and evaluates generated reports for quality and completeness.
- **Multi-Agent Workflow:** Coordinates multiple specialized components through a shared pipeline.
- **Automated Research:** Reduces manual effort involved in gathering and organizing information.
- **Streamlit Interface:** Provides a simple and interactive user experience.

## 🏗️ System Architecture

The application follows a multi-stage research workflow:

1. **User Input:** The user enters a research topic.
2. **Search Agent:** Searches the web and identifies relevant URLs.
3. **Reader Agent:** Extracts useful information from the selected webpages.
4. **Writer Chain:** Uses the collected information to generate a structured research report.
5. **Critic Chain:** Reviews the generated report and evaluates its quality.
6. **Final Output:** Presents the research report through the Streamlit application.

## 🛠️ Technologies Used

- Python
- LangChain
- Large Language Models (LLMs)
- LCEL (LangChain Expression Language)
- Web Search APIs
- Web Scraping
- Streamlit
- Python Libraries for Data Processing

## 📂 Project Structure

```text
Multi-Agent-Research-System/
│
├── app.py
├── tools.py
├── agents.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*Note: Update the project structure according to your actual files and folders.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd Multi-Agent-Research-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project directory and add the API keys required by your implementation.

```env
LLM_API_KEY=your_llm_api_key
SEARCH_API_KEY=your_search_api_key
```

*Use the actual environment variable names expected by your code.*

### 7. Run the Application

```bash
streamlit run app.py
```

## 💡 Applications

- Automated academic research
- Technology trend analysis
- Market research
- Industry analysis
- Research report generation
- Information gathering and summarization

## 📚 Key Concepts Learned

Through this project, I explored:

- Multi-Agent AI Architecture
- AI Agents and Tool Integration
- LangChain Agents
- LangChain Expression Language (LCEL)
- Prompt Engineering
- Web Search and Web Scraping
- LLM-Based Content Generation
- Automated Content Evaluation
- Agent Orchestration
- Streamlit Application Development

## 🚀 Future Enhancements

- Integrate additional research sources.
- Implement more advanced agent collaboration.
- Add PDF export functionality.
- Improve source verification and citation handling.
- Introduce persistent research history.
- Optimize research quality and execution time.

## 🙏 Acknowledgements

Inspired by the Multi-Agent AI Research System project tutorial by Sheryians AI School.

**Built with Python, LangChain, and Generative AI.**
