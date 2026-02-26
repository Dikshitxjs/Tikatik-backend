from lcore import Lcore
from routes import recipes_app, notifications_app
from dotenv import load_dotenv
import os


load_dotenv()

app = Lcore()

app.mount("/api/recipes", recipes_app)
app.mount("/api/notifications", notifications_app)



app.enable_docs()

if __name__ == "__main__":
    app.run(
        host=os.getenv("APP_HOST", "0.0.0.0"),
        port=int(os.getenv("APP_PORT", 8080)),
        debug=os.getenv("APP_DEBUG", "true") == "true"       
               
    )