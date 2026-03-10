import subprocess
import os
import sys
from send_notification import send_email

def run_automation():
    try:
        python_exe = sys.executable
        
        # 1. Generate Video
        print("Step 1: Generating video...")
        gen_result = subprocess.run([python_exe, "generate_video.py"], capture_output=True, text=True, shell=True)
        if gen_result.returncode != 0:
            raise Exception(f"Video generation failed: {gen_result.stderr}")
        print("Video generated successfully!")
        
        # 2. Upload to Instagram
        print("Step 2: Uploading to Instagram...")
        upload_result = subprocess.run([python_exe, "upload_to_instagram.py"], capture_output=True, text=True, shell=True)
        
        # Agar 2FA code maange toh terminal par dikhega
        if upload_result.stdout:
            print(upload_result.stdout)
            
        if "Reel uploaded successfully" not in upload_result.stdout:
            raise Exception(f"Instagram upload failed. Check terminal for details.")
        
        # 3. Send Success Email
        print("Step 3: Sending success email...")
        send_email("Success", "Bhai, aapka automation kaam kar gaya! Video upload ho gayi hai.")
        
    except Exception as e:
        error_msg = str(e)
        print(f"Automation failed: {error_msg}")
        send_email("Failed", error_msg)

if __name__ == "__main__":
    run_automation()