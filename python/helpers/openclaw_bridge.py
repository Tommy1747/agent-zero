import sys
import os
import urllib.request
import urllib.error
import json

# Add parent directory to sys.path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from python.helpers import dotenv, settings, runtime

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 openclaw_bridge.py <message> [profile]")
        sys.exit(1)

    message = sys.argv[1]
    profile = sys.argv[2] if len(sys.argv) > 2 else "executor"

    # Initialize environment
    runtime.initialize()
    dotenv.load_dotenv()

    # Get settings and token
    token = settings.create_auth_token()
    port = runtime.get_web_ui_port()
    host = dotenv.get_dotenv_value("WEB_UI_HOST") or "localhost"

    url = f"http://{host}:{port}/api_message"

    headers = {
        "X-API-KEY": token,
        "Content-Type": "application/json"
    }

    payload = {
        "message": message,
        "profile": profile,
        "lifetime_hours": 1
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode("utf-8"))
            print(result.get("response", "No response from agent"))
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} {e.reason}")
        try:
            error_body = e.read().decode("utf-8")
            print(f"Response: {error_body}")
        except:
            pass
        sys.exit(1)
    except Exception as e:
        print(f"Error communicating with Agent Zero: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
