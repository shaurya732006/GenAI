from flask import Flask, render_template, request
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=openai_api_key)

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    caption = ""
    if request.method == 'POST':
        description = request.form.get('description')
        mood = request.form.get('mood')

        if description and mood:
            prompt = f"Create a short, catchy, and {mood.lower()} Instagram caption for this post: {description}"
            try:
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.8,
                    max_tokens=50,
                )
                caption = response.choices[0].message.content.strip()
            except Exception as e:
                caption = f"Error: {str(e)}"
        else:
            caption = "Please provide both description and mood."

    return render_template('index.html', caption=caption)


if __name__ == "__main__":
    app.run(debug=True)
