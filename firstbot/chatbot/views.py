from django.shortcuts import render
import requests

AFFILIATEPLUS_API_URL = "https://api.affiliateplus.xyz/api/chatbot"
BOT_NAME = "ChatBot"
OWNER_NAME = "You"

def chat_page(request):
    # Load chat history from session
    history = request.session.get("history", [])

    if request.method == "POST":
        user_message = request.POST.get("message", "").strip()
        if user_message:
            # Call AffiliatePlus Free Chatbot API
            try:
                response = requests.get(AFFILIATEPLUS_API_URL, params={
                    "message": user_message,
                    "botname": BOT_NAME,
                    "ownername": OWNER_NAME
                }, timeout=5)
                response.raise_for_status()
                data = response.json()
                bot_reply = data.get("message", "Sorry, I couldn't process that.")
            except Exception as e:
                bot_reply = "AI service unavailable."

            # Save messages in session
            history.append({"role": "user", "message": user_message})
            history.append({"role": "bot", "message": bot_reply})
            request.session["history"] = history

    return render(request, "chatbot/chat.html", {"history": history})