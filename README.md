# AI Career Copilot

An AI-driven career growth platform designed to help professionals with career roadmaps, resume optimization, and interview preparation.

## Features
- **Job Matcher**: Keyword-based skill matching for job descriptions.
- **Resume Analyzer**: PDF text extraction and basic scoring for resume optimization.
- **Career Roadmap**: Personalized learning paths for various tech roles.
- **Skill Gap Analysis**: Identify missing skills for your target career role.
- **Mock Interview**: AI-generated interview questions and automated feedback.

## Technology Stack
- **Django**: Web framework.
- **Google Generative AI**: Gemini API for AI features.
- **Bootstrap 5**: Frontend styling.
- **pypdf**: PDF processing.

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd "AI CAREER COPILOT"
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   Copy `.env.example` to `.env` and fill in the required values:
   ```bash
   cp .env.example .env
   ```

4. Run migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
