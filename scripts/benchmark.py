import requests
import time

def test_model(model_name, prompt):
    url = "http://localhost:11434/api/generate"
    payload = {"model": model_name, "prompt": prompt, "stream": False}
    
    print(f"Testing {model_name}...")
    start = time.time()
    try:
        response = requests.post(url, json=payload)
        end = time.time()
        
        if response.status_code == 200:
            tokens = response.json().get("eval_count", 0)
            tps = tokens / (end - start)
            print(f"Result: {tps:.2f} tokens/sec\n")
        else:
            print(f"Failed to connect to Ollama. Status: {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Common models for 6GB VRAM
    test_models = ["qwen2.5-coder:7b", "phi4:latest"]
    prompt = "Write a Python function to sort a list of dictionaries by a specific key."
    
    for model in test_models:
        test_model(model, prompt)