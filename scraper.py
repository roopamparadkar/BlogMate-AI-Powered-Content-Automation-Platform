import requests
from bs4 import BeautifulSoup
import openai
import os
from tqdm import tqdm
import base64
from flask import Flask, render_template, request

openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

# Comment for Roopam
# Function to save content to website
def saveToWordpress(title, content):
    # Set the endpoint URL
    url = os.getenv("WORDPRESS_SITE_URL", "https://your-site.com") + "/wp-json/wp/v2/posts"

    user = os.getenv("WORDPRESS_USERNAME")
    password = os.getenv("WORDPRESS_APP_PASSWORD")

    if not user or not password:
        print("WordPress credentials not found in environment variables")
        return

    creds = user + ':' + password

    token = base64.b64encode(creds.encode())

    # Set the authentication headers
    headers = {
        'Authorization': 'Basic ' + token.decode('utf'),
        'Content-Type': 'application/json'
    }

    # Set the post data
    postData = {
        'title': title,
        'content': content,
        'status': 'draft'
    }
    # Send the request to create the new post
    response = requests.post(url, json=postData, headers=headers)

    # Check the response
    if response.status_code == 201:
        print(f'{title} Post created successfully!')
    else:
        print('An error occurred:', response.text)

# Function to scrape website article


def scrape_article(articleType,url):
    # Send a GET request to the website
    response = requests.get(url)

    # Check if the request was successful
    if response.status_code == 200:
        # Create a BeautifulSoup object with the website content
        soup = BeautifulSoup(response.content, 'html.parser')

        # Find the title of the article
        title = soup.find('h1').text.strip()

       # Find all the headings
        headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])

        # Find all the paragraphs
        paragraphs = soup.find_all('p')

        # Find all the lists (bullet points)
        lists = soup.find_all(['ul', 'ol'])

        # Extract the text content from headings, paragraphs, and lists
        content = ""
        for heading in headings:
            content += heading.text.strip() + '\n\n'
        for paragraph in paragraphs:
            content += paragraph.text.strip() + '\n\n'
        for lst in lists:
            items = lst.find_all('li')
            for item in items:
                content += '- ' + item.text.strip() + '\n'

        rewritten_content = rewrite_content(articleType,content)
        saveToWordpress(title, rewritten_content)

        return title, content, rewritten_content, 
    else:
        print('An error occurred:', response.status_code)
        return None, None, None, None

# Function to rewrite the entire content using OpenAI
def rewrite_content(articleType, content):

    if articleType == 'news':
        prompt = 'Treat yourself as a human english professional new correspondent, and generate unique news with minimum 500 words with the content. Make sure you add an introductory paragraph about the entire content, add appropriate headlines. Add quotes location name date and time appropriately. Include details like where, when, who and what happened. Make the title of the content sensational. Make it 100 percent original article'

    elif articleType == 'wiki': 
        prompt = 'Treat yourself as a professional content creator, and generate unique content with 500+ words with the content. Keep the salience score high for the main entity. Make sure you add an introductory paragraph about the entire content, add appropriate headlines (H2). Make the title of the content eye-catching and fun (H1). Mention the basic information pointwise, like stage name, birth name, position, birthday, zodiac sign, height, weight, blood type, etc., about each member from the link given above'

    elif articleType == 'webstories':
        prompt = 'Promt to be updated for webstories'

    messages = [
    {"role": "user", "content": content},
    {"role": "assistant", "content": prompt},  
]
    response = openai.ChatCompletion.create(
        model='gpt-3.5-turbo',
        messages=messages,
        temperature=0.7,
        n=1,
        stop=None,
    )

    rewritten_content = response.choices[0].message.content

    return rewritten_content


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form['url']
        articleType = request.form['articleType']
        title, content, rewritten_content = scrape_article(articleType,url)
        return render_template('result.html', title=title, content=content, rewritten_content=rewritten_content)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True,port='4500',host='0.0.0.0')