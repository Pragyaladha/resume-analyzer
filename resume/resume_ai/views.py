from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from PyPDF2 import PdfReader
import io

from .models import ResumeAnalysis
from .forms import ResumeAnalysisForm
# from .analysis import analyze_resume

from .gemini_ai import analyze_resume_with_gemini
import markdown


@login_required
def upload_resume(request):
    """
    Handle resume upload and analysis.
    """
    if request.method == 'POST':
        form = ResumeAnalysisForm(request.POST, request.FILES)
        if form.is_valid():
            resume_file = request.FILES['resume_file']
            job_role = form.cleaned_data['job_role']
            
            try:
                # Extract text from PDF
                pdf_reader = PdfReader(resume_file)
                extracted_text = ""
                
                for page in pdf_reader.pages:
                    extracted_text += page.extract_text()
                    
                ai_result = analyze_resume_with_gemini(extracted_text)
                resume_analysis = ResumeAnalysis.objects.create(
                    user=request.user,
                resume_file=resume_file,
                extracted_text=extracted_text,
                score=0,
                matched_skills="AI Generated",
                missing_skills="AI Generated",
                job_role=job_role,
                analysis_result=ai_result
)
                return redirect('result_view', pk=resume_analysis.pk)
            
            except Exception as e:
                return render(request, 'resume_ai/upload.html', {
                    'form': form,
                    'error': f'Error processing file: {str(e)}'
                })
    else:
        form = ResumeAnalysisForm()
    
    return render(request, 'resume_ai/upload.html', {'form': form})

@login_required
def result_view(request, pk):
    resume_analysis = get_object_or_404(
        ResumeAnalysis,
        pk=pk,
        user=request.user
    )

    context = {
        'resume_analysis': resume_analysis,
        'analysis_text': resume_analysis.analysis_result,
    }

    return render(request, 'resume_ai/result.html', context)


@login_required
def result_view(request, pk):
    resume_analysis = get_object_or_404(
        ResumeAnalysis,
        pk=pk,
        user=request.user
    )

    # Get raw markdown text from DB
    analysis_markdown = resume_analysis.analysis_result or ""

    # Convert markdown → HTML
    analysis_html = markdown.markdown(
        analysis_markdown,
        extensions=["extra", "nl2br"]
    )

    context = {
        'resume_analysis': resume_analysis,
        'analysis_text': analysis_html,
    }

    return render(request, 'resume_ai/result.html', context)


from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    """
    Simple dashboard view — shows a count of analyses.
    """
    total = ResumeAnalysis.objects.filter(user=request.user).count()
    return render(request, 'resume_ai/dashboard.html', {'total': total})


@login_required
def history_view(request):
    """
    List past resume analyses for the logged-in user.
    """
    analyses = ResumeAnalysis.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'resume_ai/history.html', {'analyses': analyses})


@login_required
def delete_resume(request, pk):
    """
    Delete a resume analysis owned by the user and redirect to history.
    """
    resume_obj = get_object_or_404(ResumeAnalysis, pk=pk, user=request.user)
    resume_obj.delete()
    return redirect('history')