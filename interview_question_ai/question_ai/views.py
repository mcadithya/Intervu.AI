from django.shortcuts import render, redirect
from django.views import View
from django.http import JsonResponse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from google import genai
from decouple import config
from .models import Chat
from pydantic import BaseModel
import json
import logging

logger = logging.getLogger(__name__)


client = genai.Client(api_key=config("GEMINI_API_KEY"))


class QA(BaseModel):

    question: str

    answer: str


def generate_ai_questions(topic: str, existing_qas=None, new_set=False):

    """Call Gemini API to generate Q&A sets"""

    if new_set:

        prompt = f"""
        You are an expert interviewer.
        Generate 20 NEW, non-repeated interview questions and answers about: {topic}.
        These must NOT repeat the existing ones:
        {json.dumps(existing_qas[:40] if existing_qas else [])}
        Return valid JSON like:
        [
            {{"question": "What is ...?", "answer": "..." }}
        ]
        """
    else:

        prompt = f"""
        You are a technical interviewer.
        Generate 20 interview questions and answers about: {topic}.
        Include beginner, intermediate, and advanced ones.
        Return valid JSON like:
        [
            {{"question": "What is Python?", "answer": "Python is a high-level programming language..."}}
        ]
        """

    try:

        response = client.models.generate_content(
            model=config("GEMINI_MODEL"),
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": list[QA],
            },
        )

        if response.candidates and response.candidates[0].content.parts:

            raw_text = response.candidates[0].content.parts[0].text.strip()

            return json.loads(raw_text)
        
    except Exception as e:

        logger.error("Gemini API error: %s", e)

    return [{"question": "Error", "answer": "AI failed to return valid JSON."}]


class AIHome(View):

    def get(self, request, *args, **kwargs):

        history = Chat.objects.all().order_by("-created_at")

        selected_chat = None

        chat_id = request.GET.get("chat_id")

        page = request.GET.get("page", 1)

        if chat_id:

            selected_chat = Chat.objects.filter(id=chat_id).first()

        elif history.exists():

            selected_chat = history.first()

        page_obj = None

        if selected_chat:

            try:

                qa_data = json.loads(selected_chat.answer)

            except Exception:

                qa_data = []

            paginator = Paginator(qa_data, 20)

            try:

                page_obj = paginator.page(page)

            except (EmptyPage, PageNotAnInteger):

                page_obj = paginator.page(paginator.num_pages)

        return render(request, "question_ai/page.html", {
            "history": history,
            "selected_chat": selected_chat,
            "page_obj": page_obj,
        })

    def post(self, request, *args, **kwargs):

        user_question = request.POST.get("question", "").strip()

        if not user_question:

            return render(request, "question_ai/page.html", {
                "history": Chat.objects.all().order_by("-created_at"),
                "selected_chat": None,
                "error": "Please enter a topic before submitting."
            })

        ai_answer = generate_ai_questions(user_question)

        chat = Chat.objects.create(
            question=user_question,
            answer=json.dumps(ai_answer)
        )

        paginator = Paginator(ai_answer, 20)

        try:

            page_obj = paginator.page(1)

        except EmptyPage:

            page_obj = paginator.page(paginator.num_pages)

        return render(request, "question_ai/page.html", {
            "history": Chat.objects.all().order_by("-created_at"),
            "selected_chat": chat,
            "page_obj": page_obj,
        })



@method_decorator(csrf_exempt, name='dispatch')
class LoadMoreView(View):

    def post(self, request, *args, **kwargs):

        try:
            data = json.loads(request.body.decode("utf-8"))

            chat_id = data.get("chat_id")

            page = int(data.get("page", 1))

            chat = Chat.objects.filter(id=chat_id).first()

            if not chat:

                return JsonResponse({"error": "Chat not found"}, status=404)

            try:

                prev_data = json.loads(chat.answer)

            except Exception:

                prev_data = []

            new_data = generate_ai_questions(chat.question, prev_data, new_set=True)

            
            full_data = prev_data + new_data

            chat.answer = json.dumps(full_data)

            chat.save()

            has_next = len(new_data) >= 20

            return JsonResponse({
                "qa_list": new_data,
                "has_next": has_next,
                "next_page": page + 1,
            })

        except Exception as e:

            logger.error("LoadMoreView error: %s", e)

            return JsonResponse({"error": str(e)}, status=500)



class AiDeleteView(View):

    def get(self, request, *args, **kwargs):

        uuid = kwargs.get("uuid")

        Chat.objects.filter(uuid=uuid).delete()
        
        return redirect("home")
