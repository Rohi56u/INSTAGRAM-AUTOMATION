import os
from instagrapi import Client
from dotenv import load_dotenv

load_dotenv()

def upload_reel(video_path, caption):
    cl = Client()
    username = os.getenv("INSTAGRAM_USERNAME")
    password = os.getenv("INSTAGRAM_PASSWORD")
    
    if not username or not password:
        print("Error: Instagram credentials .env file mein nahi mile.")
        return
    
    try:
        print(f"Attempting to login as {username}...")
        cl.login(username, password)
        print("Logged in successfully!")
        
        print("Uploading Reel... isme 1-2 minute lag sakte hain.")
        media = cl.clip_upload(
            video_path,
            caption=caption
        )
        print(f"Mubarak ho! Reel upload ho gayi: {media.pk}")
        return media
    except Exception as e:
        # Agar 2FA code chahiye toh yahan handle hoga
        if "two_factor_required" in str(e).lower():
            print("\n--- SECURITY CHECK ---")
            print("Aapke Instagram par 2FA on hai.")
            verification_code = input("Aapke phone par jo code aaya hai, wo yahan likhein: ")
            try:
                # Code ke saath login karein
                cl.login(username, password, verification_code=verification_code)
                print("2FA Login Successful!")
                
                print("Uploading Reel...")
                media = cl.clip_upload(video_path, caption=caption)
                print(f"Mubarak ho! Reel upload ho gayi: {media.pk}")
                return media
            except Exception as e2:
                print(f"2FA Login failed: {e2}")
        else:
            print(f"Error: {e}")
        return None

if __name__ == "__main__":
    video_path = "final_reel.mp4"
    caption = "Tactical Excellence ⚡️ #tactical #military #global #cinematic #ai"
    
    if os.path.exists(video_path):
        upload_reel(video_path, caption)
    else:
        print(f"Error: {video_path} nahi mili. Pehle video generate karein.")