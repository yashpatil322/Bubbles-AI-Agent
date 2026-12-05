
<div align="center">

# 🫧 Bubbles AI

### Your Intelligent Assistant. Right Inside WhatsApp.

An AI-powered conversational assistant that brings
the capabilities of Google Gemini directly into
WhatsApp through an automated, webhook-driven
messaging architecture.

**Just Send a Message. Let AI Handle the Rest.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Gemini_3.1_Flash_Lite-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)
![WhatsApp](https://img.shields.io/badge/WhatsApp_API-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)
![Meta](https://img.shields.io/badge/Meta_Cloud_API-0467DF?style=for-the-badge&logo=meta&logoColor=white)
![Gunicorn](https://img.shields.io/badge/Gunicorn-499848?style=for-the-badge&logo=gunicorn&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

![GitHub Stars](https://img.shields.io/github/stars/yashpatil322/bubbles-ai-whatsapp-assistant)
![GitHub Forks](https://img.shields.io/github/forks/yashpatil322/bubbles-ai-whatsapp-assistant)
![Last Commit](https://img.shields.io/github/last-commit/yashpatil322/bubbles-ai-whatsapp-assistant)
![Status](https://img.shields.io/badge/Status-Prototype-orange)

</div>

---

## 📖 About the Project

Bubbles AI is an intelligent WhatsApp assistant
designed to make artificial intelligence accessible
through everyday messaging.

Instead of switching between applications or
opening a separate AI chatbot, users can interact
with an AI assistant directly through WhatsApp.

The application uses Django to receive incoming
WhatsApp messages through webhooks, processes
user queries using Google Gemini 3.1 Flash-Lite,
and delivers generated responses through the
official Meta WhatsApp Cloud API.

The project explores conversational AI,
messaging automation, webhook-based architecture,
and third-party API integration.

---

## ✨ Key Features

### 🤖 AI-Powered Conversations

Uses Google Gemini 3.1 Flash-Lite to generate
natural language responses to incoming messages.

### 💬 Native WhatsApp Integration

Interact with the AI assistant directly through
WhatsApp without installing a separate application.

### ⚡ Automated Message Responses

Automatically processes incoming messages,
generates AI responses, and sends replies.

### 🔗 Webhook-Driven Architecture

Receives incoming messaging events through
Meta's webhook infrastructure.

### 🔐 Webhook Verification

Supports Meta's webhook subscription verification
using a configurable verification token.

### 🌐 Official Meta Cloud API

Uses the official WhatsApp Cloud API rather than
unofficial browser-based WhatsApp automation.

### 🛡️ Environment-Based API Configuration

API credentials and verification tokens are
configured through environment variables.

### 🚨 Error Handling

Provides fallback responses when AI generation
fails and handles webhook processing exceptions.

### ☁️ Deployment Support

Includes Gunicorn, WhiteNoise, and a shell-based
build script for cloud deployment preparation.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[WhatsApp User] -->|Send Message| B[Meta WhatsApp Cloud API]
    B -->|Webhook Event| C[Django Backend]
    C --> D[Message Extraction]
    D --> E[Google Gemini 3.1 Flash-Lite]
    E -->|Generated Response| F[Response Handler]
    F --> G[Meta Graph API]
    G -->|Deliver Reply| A
```

---

## ⚙️ How It Works

1. The user sends a message through WhatsApp.

2. Meta receives the message and forwards
   a webhook event to the Django backend.

3. The backend extracts the sender's phone
   number and message content.

4. The message is submitted to Google Gemini
   3.1 Flash-Lite for response generation.

5. Gemini generates a natural language response.

6. The backend constructs a WhatsApp message
   payload using the generated response.

7. The Meta Graph API delivers the reply
   to the original sender.

8. The user receives the AI-generated response
   directly inside WhatsApp.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Django 6.0.6 | Backend web framework |
| Google Gemini 3.1 Flash-Lite | AI response generation |
| Google GenAI SDK | Gemini API integration |
| WhatsApp Cloud API | Messaging infrastructure |
| Meta Graph API v21.0 | Outgoing message delivery |
| Requests | HTTP API communication |
| Python-dotenv | Environment configuration |
| SQLite | Default Django database |
| Gunicorn | WSGI application server |
| WhiteNoise | Static file serving |
| Shell Script | Deployment build automation |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
bubbles-ai-whatsapp-assistant/
│
├── assistant/
│   ├── views.py          # Webhook and AI integration
│   ├── models.py         # Application models
│   └── ...               # Django application files
│
├── config/
│   ├── settings.py       # Django configuration
│   ├── urls.py           # Application routing
│   ├── wsgi.py           # WSGI entry point
│   └── asgi.py           # ASGI entry point
│
├── .gitignore
├── build.sh              # Deployment build script
├── manage.py             # Django management utility
├── requirements.txt      # Python dependencies
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have the following:

- Python 3.12 or newer
- pip
- Git
- Google Gemini API key
- Meta Developer account
- WhatsApp Business Cloud API configuration
- Public HTTPS endpoint for webhook integration

### 1. Clone the Repository

```bash
git clone https://github.com/yashpatil322/bubbles-ai-whatsapp-assistant.git

cd bubbles-ai-whatsapp-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
GRAPH_API_TOKEN=your_meta_access_token
PHONE_NUMBER_ID=your_whatsapp_phone_number_id
VERIFY_TOKEN=your_custom_verification_token
```

| Variable | Description |
|----------|-------------|
| GEMINI_API_KEY | Google Gemini API credential |
| GRAPH_API_TOKEN | Meta Graph API access token |
| PHONE_NUMBER_ID | WhatsApp Business phone number ID |
| VERIFY_TOKEN | Custom webhook verification token |

Never commit your `.env` file or private
credentials to GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Start the Development Server

```bash
python manage.py runserver
```

The backend will be available at:

http://127.0.0.1:8000/

Webhook endpoint:

http://127.0.0.1:8000/webhook/

---

## 📲 WhatsApp Cloud API Configuration

### Step 1 — Create a Meta Developer Application

Visit:

https://developers.facebook.com/

Create an application and configure the
WhatsApp Business messaging product.

### Step 2 — Configure WhatsApp Credentials

Obtain the following from the Meta Developer
Dashboard:

- WhatsApp Phone Number ID
- Graph API Access Token
- WhatsApp Business Account configuration

Add the required credentials to your `.env` file.

### Step 3 — Configure the Webhook

Deploy the Django backend or expose it through
a secure public HTTPS endpoint.

Configure the callback URL:

```text
https://your-domain.com/webhook/
```

Enter the same verification token configured
in the environment variables.

Subscribe to the WhatsApp `messages` webhook field.

### Step 4 — Test the Assistant

Send a message to the configured WhatsApp
Business number.

The backend will receive the message,
generate an AI response, and send it back
through the WhatsApp Cloud API.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/webhook/` | Meta webhook verification |
| POST | `/webhook/` | Incoming message processing |
| GET | `/admin/` | Django administration interface |

### Webhook Verification

The GET endpoint validates the verification
token supplied by Meta and returns the
verification challenge when successful.

### Incoming Message Processing

The POST endpoint receives incoming WhatsApp
events, extracts message content, generates
AI responses, and initiates outgoing replies.

---

## 🧠 AI Integration

Bubbles AI uses the Google GenAI SDK with
the following model:

```text
gemini-3.1-flash-lite
```

The model is used to generate responses
from incoming text messages.

The current implementation processes each
message independently and does not maintain
persistent conversational memory.

---

## 💬 Example Conversations

The following are illustrative interactions.

**User:**

> Explain cloud computing in simple words.

**Bubbles AI:**

> Cloud computing means using computing
> resources such as servers, storage, and
> software over the internet instead of
> maintaining them on your own computer.

---

**User:**

> Write a Python function to reverse a string.

**Bubbles AI:**

```python
def reverse_string(text):
    return text[::-1]
```

---

**User:**

> Give me five productivity tips.

**Bubbles AI:**

> Prioritize important tasks, minimize
> distractions, take regular breaks,
> set clear goals, and review your progress.

---

## ☁️ Deployment

The repository includes a `build.sh` script
that automates the following deployment steps:

- Installing Python dependencies.
- Collecting Django static files.
- Applying database migrations.

Example production server command:

```bash
gunicorn config.wsgi:application
```

Before deploying publicly, configure secure
Django settings, webhook signature validation,
access controls, and environment variables.

---

## 🎯 Potential Use Cases

- 🤖 Personal AI assistant
- 📚 Educational and study assistance
- 💻 Programming and coding assistance
- 💬 Conversational automation
- 🏢 Customer support assistant
- 📝 Content generation
- 🌐 Multilingual conversational assistance
- 📋 Business messaging automation

---

## 🔮 Future Roadmap

- [ ] Contact-based access control
- [ ] Verified phone number whitelist
- [ ] Administrative management dashboard
- [ ] Persistent conversation history
- [ ] Context-aware conversational memory
- [ ] Custom AI personality profiles
- [ ] Consent-based personalized responses
- [ ] Multiple assistant configurations
- [ ] Human handoff and AI enable/disable controls
- [ ] Voice message transcription
- [ ] Text-to-speech voice responses
- [ ] Image and document understanding
- [ ] Multilingual response preferences
- [ ] Webhook signature validation
- [ ] Rate limiting and abuse prevention
- [ ] Asynchronous message processing
- [ ] Message deduplication
- [ ] Usage analytics dashboard
- [ ] PostgreSQL integration
- [ ] Local LLM support

---

## 🔒 Security & Privacy

Bubbles AI is currently a development prototype.

Before production use:

- Store all secrets in environment variables.
- Configure restricted allowed hosts.
- Validate incoming Meta webhook signatures.
- Implement authorized contact management.
- Add rate limiting and message deduplication.
- Avoid logging private conversation content.
- Obtain consent before processing personal data.
- Inform recipients when responses are AI-generated.
- Follow Meta's messaging policies.

Incoming message content is processed through
Google Gemini for AI response generation.

The current implementation does not provide
persistent conversation storage or custom
contact-level authorization.

---

## 📚 Official Documentation

- [Django Documentation](https://docs.djangoproject.com/)
- [Google Gemini API](https://ai.google.dev/)
- [Meta for Developers](https://developers.facebook.com/)
- [WhatsApp Cloud API](https://developers.facebook.com/docs/whatsapp/cloud-api/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)

---

## 👨‍💻 Developer

**Yash Patil**

Computer Engineering | Artificial Intelligence |
Backend Development | Software Engineering

- GitHub: [@yashpatil322](https://github.com/yashpatil322)
- Repository: [Bubbles AI](https://github.com/yashpatil322/bubbles-ai-whatsapp-assistant)

---

## 🤝 Contributing

Contributions, suggestions, and improvements
are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push to your branch.
5. Open a pull request.

---

## ⚠️ Disclaimer

Bubbles AI is an independent educational
and software development project.

It is not officially affiliated with,
endorsed by, or sponsored by Meta,
WhatsApp, or Google.

All respective trademarks belong to
their respective owners.

---

## ⭐ Support

If you find this project interesting,
consider giving the repository a star!

<div align="center">

# 🫧 Bubbles AI

### Intelligence in Every Conversation.

**Your Messages. Smarter Conversations. Endless Possibilities.**

Made with ❤️, Python, Django, and Artificial Intelligence.

</div>
