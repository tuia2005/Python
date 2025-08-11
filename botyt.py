import openai
import requests
import time
import json
import schedule
import datetime

def fetch_sports_news():
    """Fetches the latest sports news for soccer, basketball, American football, and volleyball."""
    openai.api_key = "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"
    prompt = "Provide a concise summary of today's top news in soccer, basketball, American football, and volleyball in English."
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["choices"][0]["message"]["content"].strip()

def generate_script_for_sport(sport_name, news_summary):
    """Generates a script based on the latest sports news for a specific sport and optimizes it."""
    prompt = f"Create an engaging sports news script in English for {sport_name} based on the following summary:\n{news_summary}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    script = response["choices"][0]["message"]["content"].strip()
    
    # Refining the generated script
    refine_prompt = f"Improve and optimize this script in English for {sport_name} to be clearer and more engaging:\n{script}"
    refined_response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": refine_prompt}]
    )
    
    return refined_response["choices"][0]["message"]["content"].strip()

def generate_video(script):
    """Generates a video on HeyGen using an AI avatar."""
    heygen_api_key = "NDNiNjE2ODBlMjZkNGY0MThmYmE1NzVkODczYjcyMjMtMTczNTI2MjQ2Mw=="
    url = "https://api.heygen.com/v1/video/generate"
    
    data = {
        "api_key": heygen_api_key,
        "script": script,
        "voice": "Sage",  # Voice set to Sage
        "avatar": "Artur Office Front",  # Avatar set to Artur Office Front
        "language": "en-US",  # Language set to English US
        "aspect_ratio": "16:9"
    }
    
    response = requests.post(url, json=data)
    video_id = response.json().get("video_id")
    
    if not video_id:
        raise Exception("Error generating video on HeyGen")
    
    return video_id

def get_video_url(video_id):
    """Gets the download link of the video after processing."""
    heygen_api_key = "NDNiNjE2ODBlMjZkNGY0MThmYmE1NzVkODczYjcyMjMtMTczNTI2MjQ2Mw=="
    url = f"https://api.heygen.com/v1/video/status?video_id={video_id}"
    
    while True:
        response = requests.get(url, headers={"Authorization": f"Bearer {heygen_api_key}"})
        status = response.json().get("status")
        
        if status == "completed":
            return response.json().get("video_url")
        elif status == "failed":
            raise Exception("Error processing video")
        
        time.sleep(10)  # Wait before checking again

def generate_metadata(script):
    """Generates title, description, and tags automatically in English."""
    openai.api_key = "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"
    prompt = f"Generate a title, description, and tags in English for a video based on this script:\n{script}\nOutput JSON format: {{'title': '...', 'description': '...', 'tags': ['...', '...']}}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return json.loads(response["choices"][0]["message"]["content"].strip())

def post_video_for_sport(sport_name, news_summary):
    """Fetches news, generates video, and posts it for a specific sport."""
    script = generate_script_for_sport(sport_name, news_summary)
    print(f"Generated and Refined Script for {sport_name}:", script)

    video_id = generate_video(script)
    print(f"Video processing for {sport_name}...")

    video_url = get_video_url(video_id)
    print(f"Video for {sport_name} ready! Download at:", video_url)

    metadata = generate_metadata(script)
    print(f"Title for {sport_name}:", metadata["title"])
    print(f"Description for {sport_name}:", metadata["description"])
    print(f"Tags for {sport_name}:", ", ".join(metadata["tags"]))

def post_daily_videos():
    """Posts daily videos for each sport."""
    news_summary = fetch_sports_news()
    
    # Split the news by sport
    sports = ["soccer", "basketball", "American football", "volleyball"]
    for sport in sports:
        post_video_for_sport(sport, news_summary)

# Agendar o envio diário às 21:00
schedule.every().day.at("21:00").do(post_daily_videos)

# Loop para executar o agendamento
while True:
    schedule.run_pending()
    time.sleep(60)  # Verifica o agendamento a cada minuto
