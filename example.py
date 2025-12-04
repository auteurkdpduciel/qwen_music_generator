import requests
import json

def generate_music(lyrics, prompt, api_key=None):
    """
    Example function to demonstrate how to use the music generation API
    """
    # In a real implementation, you would call the actual API endpoint
    # This is just a demonstration of the expected interface
    
    url = "http://localhost:8080/v1/musics"
    
    headers = {
        "Content-Type": "application/json"
    }
    
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    
    data = {
        "lyrics": lyrics,
        "prompt": prompt,
        "model": "music-generation-v1",
        "duration": 180
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            print("Music generation successful!")
            print(f"ID: {result['id']}")
            print(f"Filename: {result['filename']}")
            print(f"Status: {result['status']}")
            return result
        else:
            print(f"Error: {response.status_code}")
            print(response.json())
            return None
    except Exception as e:
        print(f"Exception occurred: {e}")
        return None

if __name__ == "__main__":
    # Example usage
    lyrics = """
    Verse 1:
    In the morning light I see a world so bright
    Full of colors that shine so right
    Every step I take leads me to something new
    Dreams that I'm pursuing, me and you
    
    Chorus:
    We can fly high, touch the sky
    Reach for stars that shine so bright
    Together we'll go far, you and I
    In this beautiful life
    
    Verse 2:
    When the night falls down and the stars appear
    We'll remember the moments we hold dear
    Hand in hand we'll face whatever comes our way
    Love will guide us through another day
    """
    
    prompt = "upbeat pop song with guitar and drums, tempo around 120 BPM"
    
    print("Generating music from lyrics and prompt...")
    result = generate_music(lyrics, prompt)
    
    if result:
        print("\nGenerated music details:")
        print(json.dumps(result, indent=2))