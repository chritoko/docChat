from ibm_watsonx_ai import APIClient
from ibm_watsonx_ai import Credentials

# 1. Setup your info
API_KEY = "ApiKey-fcd75603-1177-43f9-80de-0da10d4faa4a"
PROJECT_ID = "26fef26b-5f16-4ac3-b6b5-e8f94c310357"
URL = "https://eu-de.ml.cloud.ibm.com"

def test_connection():
    try:
        # 2. Configure Credentials
        credentials = Credentials(
            url=URL,
            api_key=API_KEY
        )
        
        # 3. Initialize Client
        client = APIClient(credentials)
        client.set.default_project(PROJECT_ID)
        
        # 4. Try a simple action (Listing models)
        print("✅ Connection Successful!")
        print(f"Project Name: {client.set.default_project}")
        
        # List the first 5 available models just to see if it works
        models = client.foundation_models.get_entities()
        print(f"Successfully retrieved {len(models)} model types from IBM Cloud.")
        
    except Exception as e:
        print(f"❌ Connection Failed: {str(e)}")

if __name__ == "__main__":
    test_connection()