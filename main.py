from fastapi import FastAPI

# Initialize the app
app = FastAPI()

# This is a "Route". It tells the app what to do when someone visits the homepage "/"
@app.get("/")
def read_root():
    return {
        "status": "Active",
        "message": "My AI Internship Journey Starts Here!",
        "deploy_target": "Render"
    }

# This is just a test route to show we can have multiple pages
@app.get("/health")
def health_check():
    return {"health": "Good"}