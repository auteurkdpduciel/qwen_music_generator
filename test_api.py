import subprocess
import time
import requests
import json

def test_api():
    # Start the server in the background
    print("Starting the music generation API server...")
    server_process = subprocess.Popen(['python', 'app.py'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Wait a moment for the server to start
    time.sleep(3)
    
    try:
        # Test the health endpoint
        print("Testing health endpoint...")
        response = requests.get('http://localhost:8080/health')
        assert response.status_code == 200
        health_data = response.json()
        assert health_data['status'] == 'healthy'
        print("✓ Health endpoint test passed")
        
        # Test the music generation endpoint
        print("Testing music generation endpoint...")
        test_data = {
            'lyrics': 'Hello world, this is a test song',
            'prompt': 'upbeat pop song'
        }
        response = requests.post(
            'http://localhost:8080/v1/musics',
            headers={'Content-Type': 'application/json'},
            data=json.dumps(test_data)
        )
        assert response.status_code == 200
        music_data = response.json()
        
        # Verify the response has required fields
        assert 'id' in music_data
        assert 'filename' in music_data
        assert 'lyrics' in music_data
        assert 'prompt' in music_data
        assert 'status' in music_data
        assert music_data['status'] == 'completed'
        assert music_data['lyrics'] == test_data['lyrics']
        assert music_data['prompt'] == test_data['prompt']
        
        print("✓ Music generation endpoint test passed")
        print(f"Generated music ID: {music_data['id']}")
        print(f"Generated filename: {music_data['filename']}")
        
        # Test the get music endpoint
        print("Testing get music endpoint...")
        music_id = music_data['id']
        response = requests.get(f'http://localhost:8080/v1/musics/{music_id}')
        assert response.status_code == 200
        get_music_data = response.json()
        assert get_music_data['id'] == music_id
        assert get_music_data['status'] == 'completed'
        
        print("✓ Get music endpoint test passed")
        print("All tests passed! ✓")
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        raise
    finally:
        # Stop the server
        server_process.terminate()
        server_process.wait()
        print("Server stopped.")

if __name__ == '__main__':
    test_api()