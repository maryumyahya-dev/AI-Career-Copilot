import os
import re
from google import genai
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import JobMatcherForm, ResumeUploadForm, RoadmapForm, SkillGapForm, MockInterviewForm, AnswerForm
from .models import JobMatcherHistory, ResumeAnalysis, CareerRoadmap, SkillGapHistory, ROLE_REQUIRED_SKILLS, MockInterviewSession, InterviewQuestion
from pypdf import PdfReader
from pypdf.errors import PdfReadError

# Initialize Gemini Client
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def get_ai_response(prompt):
    try:
        response = client.models.generate_content(
            model='gemini-3.1-flash-lite',
            contents=prompt,
        )
        return response.text
    except Exception:
        # Error logged internally or handled silently to avoid exposing details
        return None

@login_required
def job_matcher(request):
    if request.method == 'POST':
        form = JobMatcherForm(request.POST)
        if form.is_valid():
            job_desc = form.cleaned_data['job_description'].lower()
            user_skills = request.user.profile.skills.lower().split(',')
            
            matches = [s.strip() for s in user_skills if s.strip() in job_desc]
            match_percentage = (len(matches) / max(len(user_skills), 1)) * 100
            
            history = JobMatcherHistory.objects.create(
                user=request.user,
                job_description=job_desc[:500],
                match_percentage=int(match_percentage),
                matching_skills=', '.join(matches),
                missing_skills="Compare with full J.D. for details",
                recommendations="Focus on matching more keywords."
            )
            return render(request, 'ai_features/job_match_result.html', {'result': history})
    else:
        form = JobMatcherForm()
    return render(request, 'ai_features/job_matcher.html', {'form': form})

@login_required
def resume_analyzer(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                uploaded_file = form.cleaned_data['file']
                if not uploaded_file.name.lower().endswith('.pdf'):
                    messages.error(request, "Only PDF files are allowed")
                    return render(request, 'ai_features/resume_analyzer.html', {'form': form})

                reader = PdfReader(uploaded_file)
                
                if reader.is_encrypted:
                    messages.error(request, "This PDF is encrypted. Please upload an unencrypted file.")
                    return redirect('ai_features:resume_analyzer')

                text = ""
                for page in reader.pages:
                    content = page.extract_text()
                    if content:
                        text += content.lower()
                
                if not text.strip():
                    messages.error(request, "Could not extract text from this PDF. Please check the file.")
                    return redirect('ai_features:resume_analyzer')
                
                score = 0
                missing = []
                sections = ['education', 'skills', 'experience', 'projects']
                for section in sections:
                    if section in text:
                        score += 25
                    else:
                        missing.append(section)
                
                analysis = form.save(commit=False)
                analysis.user = request.user
                analysis.score = score
                analysis.feedback = "Rule-based checklist score."
                analysis.missing_sections = ', '.join(missing) if missing else "None"
                analysis.save()
                return redirect('ai_features:resume_history')
                
            except PdfReadError:
                messages.error(request, "The file appears to be corrupted.")
            except Exception as e:
                messages.error(request, "An error occurred while processing the file.")
    else:
        form = ResumeUploadForm()
    return render(request, 'ai_features/resume_analyzer.html', {'form': form})

@login_required
def resume_history(request):
    analyses = ResumeAnalysis.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'ai_features/resume_history.html', {'analyses': analyses})

# Roadmap Data
ROADMAP_TEMPLATES = {
    'python_dev': {
        'Beginner': ['Python Basics', 'Data Structures', 'Git'],
        'Intermediate': ['Django/Flask', 'Database Design', 'REST APIs'],
        'Advanced': ['System Design', 'Deployment', 'Testing']
    },
    'ai_eng': {
        'Beginner': ['Python', 'Linear Algebra', 'Calculus'],
        'Intermediate': ['ML Algorithms', 'Deep Learning', 'Computer Vision'],
        'Advanced': ['LLMs', 'Model Deployment', 'Research Papers']
    },
    'data_sci': {
        'Beginner': ['Statistics', 'Python for DS', 'NumPy'],
        'Intermediate': ['Pandas', 'Matplotlib', 'Data Cleaning'],
        'Advanced': ['Machine Learning', 'Big Data', 'Dashboarding']
    },
    'web_dev': {
        'Beginner': ['HTML/CSS', 'JavaScript Basics', 'Responsive Design'],
        'Intermediate': ['React/Vue', 'API Integration', 'Authentication'],
        'Advanced': ['Web Performance', 'Security', 'Next.js']
    },
    'ml_eng': {
        'Beginner': ['Python', 'Stats', 'Probability'],
        'Intermediate': ['ML Libraries', 'Model Evaluation', 'Data Pipelines'],
        'Advanced': ['Deployment at Scale', 'Model Optimization', 'Monitoring']
    }
}

@login_required
def career_roadmap(request):
    if request.method == 'POST':
        form = RoadmapForm(request.POST)
        if form.is_valid():
            goal = form.cleaned_data['goal']
            data = ROADMAP_TEMPLATES.get(goal, {})
            # Store in simplified JSON structure
            formatted_data = {phase: [{'task': t, 'completed': False} for t in tasks] for phase, tasks in data.items()}
            roadmap = CareerRoadmap.objects.create(user=request.user, goal=goal, roadmap_data=formatted_data)
            return redirect('ai_features:roadmap_detail', roadmap_id=roadmap.id)
    else:
        form = RoadmapForm()
    return render(request, 'ai_features/roadmap_generator.html', {'form': form})

@login_required
def roadmap_detail(request, roadmap_id):
    roadmap = get_object_or_404(CareerRoadmap, id=roadmap_id, user=request.user)
    
    if request.method == 'POST':
        # Handle toggle completion logic
        phase = request.POST.get('phase')
        task_idx = int(request.POST.get('task_idx'))
        roadmap.roadmap_data[phase][task_idx]['completed'] = not roadmap.roadmap_data[phase][task_idx]['completed']
        roadmap.save()
        return redirect('ai_features:roadmap_detail', roadmap_id=roadmap.id)

    # Calculate Progress
    total = sum(len(tasks) for tasks in roadmap.roadmap_data.values())
    completed = sum(t['completed'] for tasks in roadmap.roadmap_data.values() for t in tasks)
    progress = int((completed / total) * 100) if total > 0 else 0
    
    return render(request, 'ai_features/roadmap_detail.html', {'roadmap': roadmap, 'progress': progress})

@login_required
def roadmap_history(request):
    roadmaps = CareerRoadmap.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'ai_features/roadmap_history.html', {'roadmaps': roadmaps})

@login_required
def skill_gap_analysis(request):
    if request.method == 'POST':
        form = SkillGapForm(request.POST)
        if form.is_valid():
            role = form.cleaned_data['target_role']
            required = ROLE_REQUIRED_SKILLS.get(role, [])
            
            profile_skills_raw = request.user.profile.skills.lower()
            current_skills = [s.strip() for s in profile_skills_raw.split(',') if s.strip()]
            
            matching = [s for s in required if s in current_skills]
            missing = {s: 'High' for s in required if s not in current_skills}
            
            match_percentage = int((len(matching) / len(required)) * 100) if required else 0
            
            analysis = SkillGapHistory.objects.create(
                user=request.user,
                target_role=role,
                match_percentage=match_percentage,
                matching_skills=matching,
                missing_skills=missing
            )
            return redirect('ai_features:skill_gap_detail', analysis_id=analysis.id)
    else:
        form = SkillGapForm()
    return render(request, 'ai_features/skill_gap_analysis.html', {'form': form})

@login_required
def skill_gap_detail(request, analysis_id):
    analysis = get_object_or_404(SkillGapHistory, id=analysis_id, user=request.user)
    return render(request, 'ai_features/skill_gap_detail.html', {'analysis': analysis})

@login_required
def skill_gap_history(request):
    analyses = SkillGapHistory.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'ai_features/skill_gap_history.html', {'analyses': analyses})

@login_required
def mock_interview_start(request):
    if request.method == 'POST':
        form = MockInterviewForm(request.POST)
        if form.is_valid():
            session = form.save(commit=False)
            session.user = request.user
            session.save()
            
            prompt = (f"Generate 3 distinct interview questions for a {session.difficulty} level {session.interview_type} "
                      f"interview for the role of {session.get_role_display()}. "
                      "Return only the questions separated by '|||'.")
            
            questions_text = get_ai_response(prompt)
            if questions_text:
                questions = questions_text.split('|||')
            else:
                questions = [f"Tell me about your experience with {session.role}.", 
                             "What are your core strengths?", "How do you handle conflict?"]
            
            for q in questions[:3]:
                InterviewQuestion.objects.create(session=session, question_text=q.strip())
            
            return redirect('ai_features:mock_interview_session', session_id=session.id)
    else:
        form = MockInterviewForm()
    return render(request, 'ai_features/mock_interview_start.html', {'form': form})

@login_required
def mock_interview_session(request, session_id):
    session = get_object_or_404(MockInterviewSession, id=session_id, user=request.user)
    
    if session.is_completed:
        return render(request, 'ai_features/mock_interview_session.html', {'session': session, 'questions': session.questions.all()})

    if request.method == 'POST':
        question_id = request.POST.get('question_id')
        question = get_object_or_404(InterviewQuestion, id=question_id, session=session)
        
        # Only allow answering if not already answered
        if not question.user_answer:
            form = AnswerForm(request.POST, instance=question)
            if form.is_valid():
                ans = form.save(commit=False)
                
                eval_prompt = (f"Evaluate this answer for a {session.role} role interview question: '{question.question_text}'. "
                               f"Answer: '{ans.user_answer}'. "
                               "Provide feedback and a score out of 100 in the format: 'Score: [0-100] | Feedback: [text]'")
                
                ai_eval = get_ai_response(eval_prompt)
                if ai_eval:
                    score_match = re.search(r'Score:\s*(\d{1,3})', ai_eval)
                    feedback_match = re.search(r'Feedback:\s*(.*)', ai_eval, re.DOTALL)
                    
                    if score_match and feedback_match:
                        score = int(score_match.group(1))
                        if 0 <= score <= 100:
                            ans.score = score
                            ans.feedback = feedback_match.group(1).strip()
                        else:
                            ans.feedback = f"Answer recorded. AI returned invalid score: {score}. Feedback: {feedback_match.group(1).strip()}"
                    else:
                        ans.feedback = "Answer recorded. Could not parse AI score format."
                else:
                    ans.feedback = "Answer recorded. AI evaluation currently unavailable."
                
                ans.save()
            return redirect('ai_features:mock_interview_session', session_id=session.id)
            
    questions = session.questions.all()
    if all(q.user_answer for q in questions) and not session.is_completed:
        session.is_completed = True
        session.save()
        
    return render(request, 'ai_features/mock_interview_session.html', {
        'session': session,
        'questions': questions,
        'form': AnswerForm()
    })

@login_required
def mock_interview_history(request):
    sessions = MockInterviewSession.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'ai_features/mock_interview_history.html', {'sessions': sessions})
