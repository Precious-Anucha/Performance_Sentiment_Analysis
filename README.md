# Performance Evaluation Reasoning API

## Overview
This project provides a FastAPI-based backend service that leverages Azure OpenAI to generate detailed, professional explanations for why an employee belongs to a specific performance quadrant based on their evaluation scores. The API is designed for integration with HR systems, dashboards, or any application that requires automated, AI-generated feedback for performance reviews.

## Features
- **RESTful API**: Built with FastAPI for high performance and easy integration.
- **OpenAI Integration**: Uses Azure OpenAI's GPT-4o model to generate human-like, context-aware explanations.
- **Structured Output**: Returns results as individual key-value pairs for easy consumption by frontend or other backend services.
- **CORS Enabled**: Ready for cross-origin requests from web clients.
- **Robust JSON Parsing**: Handles and sanitizes AI output to ensure valid JSON responses.

## Folder Structure
```
Functions/
    main.py           # FastAPI app and OpenAI integration
    prompt.py         # Prompt builder for OpenAI requests
    requirements.txt  # Python dependencies
```

## How It Works
1. **Input**: The API receives a POST request with `performance_score`, `skills_score`, and optionally a `quadrant_level`.
2. **Prompt Construction**: The backend builds a prompt for the OpenAI model, instructing it to explain the employee's placement in a 9-box grid.
3. **AI Reasoning**: The OpenAI model generates a JSON-formatted explanation, including:
    - `performance_score`
    - `skills_score`
    - `quadrant` (number 1-9)
    - `quadrant_label` (e.g., "High Potential / High Performance")
    - `reason` (detailed explanation)
4. **Output**: The API parses and returns the explanation as a JSON object with individual fields.

## API Usage

### Endpoint
```
POST /generate-reason
```

### Request Body
```
{
  "performance_score": 85,
  "skills_score": 70
}
```

### Response
```
{
  "performance_score": 85,
  "skills_score": 70,
  "quadrant": 9,
  "quadrant_label": "High Potential / High Performance",
  "reason": "This employee consistently exceeds expectations..."
}
```

If the AI response cannot be parsed as JSON, the API will return:
```
{
  "reason": "<raw AI response>"
}
```

## Setup Instructions

### 1. Clone the Repository
```
git clone <your-repo-url>
cd Perform/Functions
```

### 2. Install Dependencies
It is recommended to use a virtual environment:
```
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the `Functions` directory with the following content:
```
api_version=2024-12-01-preview
endpoint=https://<your-azure-openai-endpoint>
subscription_key=<your-azure-openai-key>
deployment=gpt-4o
```

### 4. Run the API Server
```
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:9091` by default.

## File Descriptions
- **main.py**: Contains the FastAPI app, endpoint definition, OpenAI API call, and response parsing logic.
- **prompt.py**: Builds the prompt for the OpenAI model, instructing it to return a JSON-formatted explanation.
- **requirements.txt**: Lists all Python dependencies (e.g., `openai`, `fastapi`, `uvicorn`, `python-dotenv`, `pydantic`).

## Example cURL Request
```
curl -X POST "http://127.0.0.1:9091/generate-reason" \
     -H "Content-Type: application/json" \
     -d '{"performance_score": 85, "skills_score": 70}'
```

## Customization
- **Prompt Engineering**: You can modify `prompt.py` to change how the prompt is constructed or to add more context for the AI.
- **Quadrant Logic**: If you want to assign quadrants programmatically instead of via AI, you can add logic in `main.py` before calling OpenAI.

## Troubleshooting
- **JSON Parsing Errors**: If the AI response is not valid JSON, the API will return the raw response in the `reason` field.
- **Authentication Errors**: Ensure your Azure OpenAI credentials and endpoint are correct in the `.env` file.
- **Dependency Issues**: Run `pip install -r requirements.txt` to ensure all packages are installed.


## Contact
For questions or support, contact the project developer.
