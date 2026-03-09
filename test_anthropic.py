import os
import anthropic
import sys

# Khoi tao client. Ban co the thay "sk-your-key" bang key that cua ban
# hoac set bien moi truong EZAI_API_KEY
api_key = os.environ.get("EZAI_API_KEY", "sk-your-key")

try:
    client = anthropic.Anthropic(
        api_key=api_key,
        base_url="https://ezaiapi.com"
    )

    print("Testing connection with Claude...")
    # Claude
    msg_claude = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": "Hello!"}]
    )
    print("Claude response:", msg_claude.content[0].text)

    print("\nTesting connection with GPT...")
    # GPT — same client, just change model
    msg_gpt = client.messages.create(
        model="gpt-4.1",  
        max_tokens=1024,
        messages=[{"role": "user", "content": "Hello GPT!"}]
    )
    print("GPT response:", msg_gpt.content[0].text)

    print("\nTesting connection with Gemini...")
    # Gemini
    msg_gemini = client.messages.create(
        model="gemini-2.5-pro", 
        max_tokens=1024,
        messages=[{"role": "user", "content": "Hello Gemini!"}]
    )
    print("Gemini response:", msg_gemini.content[0].text)
    
except anthropic.AuthenticationError as e:
    print(f"\n[Authentication Error] API Key Chua hop le (401): {e}")
    print("-> Dieu nay chung to Client da goi DUNG endpoint ezaiapi.com, nhung API Key khong hop le.")
except anthropic.APIConnectionError as e:
    print(f"\n[Connection Error] Khong the ket noi: {e}")
except anthropic.APIStatusError as e:
    print(f"\n[API Error] Server tra ve loi: {e.status_code} - {e.response}")
except Exception as e:
    print(f"\n[Other Error] {e}")
