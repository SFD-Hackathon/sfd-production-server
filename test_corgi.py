import requests
import time
import json
import sys

BASE_URL = "http://localhost:8000"

def test_corgi_drama():
    print("🐶 Creating Corgiberg drama...")
    premise = "adventure of corgiberg let his company pawbook to reach AGI in the kingdom of animal, 5 episodes"
    drama_id = "corgiberg-agi"
    
    try:
        # Create drama
        response = requests.post(
            f"{BASE_URL}/dramas",
            json={"premise": premise, "id": drama_id},
        )
        
        print(f"Create Status: {response.status_code}")
        if response.status_code != 202:
            print(f"Error: {response.text}")
            return

        data = response.json()
        job_id = data["jobId"]
        print(f"Job ID: {job_id}")
        
        # Poll status
        print("⏳ Waiting for generation...")
        start_time = time.time()
        while True:
            if time.time() - start_time > 300:  # 5 minute timeout
                print("Timeout waiting for job")
                break
                
            status_res = requests.get(f"{BASE_URL}/dramas/{drama_id}/jobs/{job_id}")
            if status_res.status_code != 200:
                print(f"Error checking status: {status_res.status_code}")
                time.sleep(5)
                continue
                
            status_data = status_res.json()
            status = status_data["status"]
            print(f"Status: {status}")
            
            if status == "completed":
                print("✅ Generation completed!")
                break
            elif status == "failed":
                print(f"❌ Generation failed: {status_data.get('error')}")
                break
                
            time.sleep(5)
            
        # Get drama details
        print("\n📖 Fetching drama details...")
        drama_res = requests.get(f"{BASE_URL}/dramas/{drama_id}")
        if drama_res.status_code == 200:
            drama = drama_res.json()
            print(f"Title: {drama['title']}")
            print(f"Description: {drama['description']}")
            print(f"Characters: {len(drama['characters'])}")
            for char in drama['characters']:
                print(f"- {char['name']}: {char['description'][:50]}...")
        else:
            print("Failed to fetch drama details")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    test_corgi_drama()
