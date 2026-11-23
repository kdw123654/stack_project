import os

from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_ANON_KEY = os.environ["SUPABASE_ANON_KEY"]
SUPABASE_SERVICE_KEY = os.environ["SUPABASE_SERVICE_KEY"] 
ALLOWED_EMAIL_DOMAIN = os.getenv("ALLOWED_EMAIL_DOMAIN", "suwon.ac.kr")
STORAGE_BUCKET = os.getenv("STORAGE_BUCKET", "files")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",")
SOFFICE_PATH = os.getenv("SOFFICE_PATH", "soffice")
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
GEMINI_MODEL = os.getenv("GEMINI_MODEL", 'gemini-3.1-flash-lite')

# 공지 분류 AI: UPSTAGE_API_KEY가 있으면 Upstage Solar, 없으면 Gemini (둘 다 OpenAI 호환 주소)
UPSTAGE_API_KEY = os.getenv("UPSTAGE_API_KEY", "").strip()
if UPSTAGE_API_KEY:
    LLM_URL = "https://api.upstage.ai/v1/chat/completions"
    LLM_API_KEY = UPSTAGE_API_KEY
    LLM_MODEL = os.getenv("UPSTAGE_MODEL", "solar-pro4")
    LLM_IMAGES = False  # Solar는 이미지 입력을 받지 않아요 → 포스터 이미지는 빼고 본문 글만 보내요
else:
    LLM_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
    LLM_API_KEY = GEMINI_API_KEY
    LLM_MODEL = GEMINI_MODEL
    LLM_IMAGES = True
CRON_SECRET = os.getenv("CRON_SECRET","")
DATA_GO_KR_API_KEY = os.getenv("DATA_GO_KR_API_KEY", "").strip()
