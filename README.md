# AI Career Copilot

**Your Personal AI-Powered Career Development Assistant**

AI Career Copilot is a web-based career development platform designed to help students and job seekers navigate their professional journeys. It brings career planning, skill assessment, resume analysis, job matching, and interview preparation into one place.

Built with Django and Python, the platform combines practical career tools with AI-powered capabilities to make career preparation more organized, accessible, and effective.

---

## Key Features

### 1. Personalized Career Dashboard
- Centralized career overview.
- Track job applications.
- Manage career-related information.
- Access career tools from one dashboard.

### 2. Job Matcher
- Compare your skills with job requirements.
- Identify matching and missing skills.
- Get a better understanding of job suitability.
- Save job-matching history.

### 3. Resume Analyzer
- Upload resumes in PDF format.
- Extract resume content using PDF processing.
- Analyze resume information.
- Receive useful feedback for resume improvement.
- Maintain previous analysis records.

### 4. Career Roadmap
- Explore career development paths.
- Get structured guidance toward career goals.
- Understand the skills and learning areas needed for professional growth.

### 5. Skill Gap Analysis
- Evaluate your existing skills against a target role.
- Identify missing or underdeveloped skills.
- Understand which areas need improvement.
- Track previous skill gap analyses.

### 6. AI Mock Interview
- Start role-based mock interview sessions.
- Practice answering interview questions.
- Receive AI-generated feedback and evaluation.
- Review interview performance and previous sessions.

### 7. User Authentication and Profile
- User registration and login.
- Authentication using Django.
- Personalized user profiles.
- Manage education, skills, interests, and career goals.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| SQLite | Database |
| HTML5 | Frontend Structure |
| CSS3 | Styling |
| JavaScript | Frontend Interactions |
| Bootstrap | Responsive UI Components |
| Gemini API | AI-Powered Functionality |
| PyPDF | PDF Text Extraction |
| Git & GitHub | Version Control |

---

## Project Architecture

The project follows a modular Django architecture.

```text
AI-CAREER-COPILOT/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── dashboard/
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── ai_features/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── tests.py
│
├── core/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── templates/
├── static/
├── media/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Installation and Setup

Follow these steps to run AI Career Copilot locally.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd "AI CAREER COPILOT"
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root and configure the required environment variables.

Example:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
GEMINI_API_KEY=your_gemini_api_key
```

Use the exact variable names expected by your project's settings and AI integration. Never upload actual API keys or secret credentials to GitHub.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

---

## Testing

Run Django system checks:

```bash
python manage.py check
```

Run project tests:

```bash
python manage.py test
```

These commands help verify application configuration and automated test cases.

---

## Security

- Environment variables are used for sensitive configuration.
- API keys and secret credentials should not be committed.
- `.env` should remain excluded through `.gitignore`.
- Django authentication manages user access.
- Resume uploads are subject to file validation.

---

## Project Goals

AI Career Copilot aims to:

- Simplify career planning for students and fresh graduates.
- Help users identify skill gaps.
- Improve resume preparation.
- Provide practical interview preparation.
- Support informed job-search decisions.
- Bring essential career development tools together in one platform.

---

## Future Improvements

Potential areas for future development include:

- Advanced job recommendation systems.
- More detailed resume evaluation.
- Personalized learning recommendations.
- Enhanced interview performance analytics.
- Additional career insights and progress tracking.

---

## Developer

**Maryam Yahya**

BSCS Student | Python Developer | Aspiring AI Engineer

Interested in Artificial Intelligence, Generative AI, and building practical AI-powered applications.

---

## Project Status

AI Career Copilot is a practical learning and portfolio project built with Python, Django, and AI integration.

---

If you find this project interesting, feel free to explore the repository and share your feedback.

**Developed using Python and Django.**