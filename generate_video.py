import os
import requests
import random
from moviepy import VideoFileClip
from dotenv import load_dotenv

# .env file se keys load karne ke liye
load_dotenv()

def download_pexels_video(query, api_key):
    try:
        url = f"https://api.pexels.com/videos/search?query={query}&per_page=15&orientation=portrait"
        headers = {"Authorization": api_key}
        response = requests.get(url, headers=headers)
        data = response.json()
        
        if "videos" in data and len(data["videos"]) > 0:
            # Random video select karega taki roz naya content mile
            video_data = random.choice(data["videos"])
            # Sabse acchi quality wali link uthayega
            video_url = video_data["video_files"][0]["link"]
            
            print(f"Downloading video from Pexels: {video_data['url']}")
            video_response = requests.get(video_url)
            with open("base_video.mp4", "wb") as f:
                f.write(video_response.content)
            return "base_video.mp4"
        else:
            print("Pexels par koi video nahi mili.")
            return None
    except Exception as e:
        print(f"Pexels download error: {e}")
        return None

def create_cinematic_video(input_video, output_path):
    try:
        # Video load karein
        clip = VideoFileClip(input_video)
        
        # Agar video 10 sec se badi hai toh cut karein
        if clip.duration > 10:
            clip = clip.subclipped(0, 10)
        
        # Video ko Instagram Reels ke size (1080x1920) mein fit karein
        clip = clip.resized(height=1920)
        if clip.width > 1080:
            clip = clip.cropped(x_center=clip.width/2, width=1080)
            
        print("Rendering final video...")
        # Windows par compatibility ke liye temp_audiofile use kiya hai
        clip.write_videofile(output_path, codec="libx264", audio_codec="aac", temp_audiofile='temp-audio.m4a', remove_temp=True)
        clip.close()
        return True
    except Exception as e:
        print(f"Video processing error: {e}")
        return False

if __name__ == "__main__":
    # .env se key uthayega
    PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
    
    if not PEXELS_API_KEY or "YOUR_FREE" in PEXELS_API_KEY:
        print("Error: .env file mein Pexels API Key sahi se bharein!")
        video_path = None
    else:
        print("Step 1: Pexels se video fetch kar rahe hain...")
        video_path = download_pexels_video("tactical military", PEXELS_API_KEY)
    
    if video_path and os.path.exists(video_path):
        print("Step 2: Video ko cinematic bana rahe hain...")
        success = create_cinematic_video(video_path, "final_reel.mp4")
        if success:
            print(f"Mubarak ho! Video taiyaar hai: final_reel.mp4")
        else:
            print("Video banane mein dikkat aayi.")
    else:
        print("Base video nahi mil payi. Internet ya API key check karein.")