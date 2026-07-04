import os
import json
import requests
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from google import genai
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# --- Configuration ---
GRAPH_API_TOKEN = os.getenv("GRAPH_API_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MY_SECRET_VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")

# Initialize the Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

def get_gemini_response(user_text):
    """Sends the user's text to Gemini 3.1 Flash-Lite and returns the AI's response."""
    try:
        response = client.models.generate_content(
            model='gemini-3.1-flash-lite',
            contents=user_text,
        )
        return response.text
    except Exception as e:
        print(f"Gemini Error: {e}")
        return "I'm having trouble thinking right now. Please try again later."

def send_whatsapp_message(to_number, text_content):
    """Sends a text message back to the user via Meta Cloud API."""
    url = f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {GRAPH_API_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to_number,
        "type": "text",
        "text": {
            "preview_url": False,
            "body": text_content
        }
    }
    requests.post(url, headers=headers, json=data)

@csrf_exempt
def whatsapp_webhook(request):
    if request.method == 'GET':
        mode = request.GET.get('hub.mode')
        token = request.GET.get('hub.verify_token')
        challenge = request.GET.get('hub.challenge')
        
        if mode == 'subscribe' and token == MY_SECRET_VERIFY_TOKEN:
            return HttpResponse(challenge, status=200)
        return HttpResponse('Verification failed', status=403)
            
    elif request.method == 'POST':
        try:
            body = json.loads(request.body.decode('utf-8'))
            entries = body.get('entry', [])
            for entry in entries:
                changes = entry.get('changes', [])
                for change in changes:
                    value = change.get('value', {})
                    messages = value.get('messages', [])
                    
                    for msg in messages:
                        sender_phone = msg.get('from')  
                        msg_text = msg.get('text', {}).get('body')
                        
                        print(f"\n[USER]: {msg_text}")
                        
                        # 1. Ask Gemini to generate a response
                        ai_reply = get_gemini_response(msg_text)
                        print(f"[AGENT]: {ai_reply}\n")
                        
                        # 2. Send Gemini's response back to WhatsApp
                        send_whatsapp_message(sender_phone, ai_reply)
                        
            return JsonResponse({'status': 'success'}, status=200)
            
        except Exception as e:
            print(f"Webhook Error: {str(e)}")
            return JsonResponse({'status': 'error'}, status=400)