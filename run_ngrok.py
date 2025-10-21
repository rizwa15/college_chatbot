from pyngrok import ngrok
from app import app  # your Flask app

# Open a ngrok tunnel on port 5000
public_url = ngrok.connect(5000)
print("Public URL:", public_url)

# Start Flask app
app.run(port=5000)
