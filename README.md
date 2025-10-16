# BlogMate - Article Scraper and Rewriter

**BlogMate** is a Flask-based web application that automates the process of content creation by scraping articles from external websites, rewriting them using OpenAI's GPT-3.5, and automatically publishing them to a WordPress blog.

## 🎯 Purpose and Functionality

The application serves as an automated content generation tool for blog management, specifically designed to:
- Extract content from web articles
- Rewrite content using AI to create original versions
- Automatically publish the rewritten content to WordPress as draft posts

## 🏗️ Architecture

### Core Components

1. **Flask Web Application** (`scraper.py`)
   - Serves as the main application controller
   - Handles HTTP requests and routing
   - Coordinates scraping, rewriting, and publishing workflows

2. **Web Interface** (HTML Templates)
   - Simple, Bootstrap-styled user interface
   - URL input form with article type selection
   - Results page confirmation

### Key Features

#### 📰 Multi-Type Article Processing
The application supports three different article types, each with specialized prompting:

- **News Articles**: Generates professional news content with sensational titles, quotes, location details, and comprehensive coverage (who, what, where, when)
- **Wiki Articles**: Creates detailed biographical or informational content with structured headings and member information
- **Web Stories**: Framework exists but requires prompt implementation

#### 🤖 AI-Powered Content Rewriting
- Integrates OpenAI GPT-3.5-turbo for intelligent content rewriting
- Type-specific prompts ensure appropriate tone and structure
- Minimum 500-word requirement for substantial content

#### 🔗 WordPress Integration
- Automated publishing to WordPress via REST API
- Secure authentication using environment variables
- Posts are saved as drafts for review before publication

#### 🕷️ Web Scraping Capabilities
- Extracts titles, headings (H1-H6), paragraphs, and lists
- Uses BeautifulSoup for reliable HTML parsing
- Handles various content structures automatically

## 🛠️ Technical Stack

- **Backend**: Python Flask framework
- **Web Scraping**: BeautifulSoup4, Requests
- **AI Processing**: OpenAI API (GPT-3.5-turbo)
- **Frontend**: HTML templates with Bootstrap 5.3.0 styling
- **Publishing**: WordPress REST API integration

## 📋 Installation and Setup

### Prerequisites
- Python 3.7 or higher
- OpenAI API key
- WordPress site with REST API enabled
- WordPress application password

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd blogmate-main
   ```

2. **Install dependencies**
   ```bash
   pip install flask requests beautifulsoup4 openai tqdm
   ```

3. **Set up environment variables**
   Create a `.env` file or set the following environment variables:
   ```bash
   export OPENAI_API_KEY="your-openai-api-key"
   export WORDPRESS_SITE_URL="https://your-wordpress-site.com"
   export WORDPRESS_USERNAME="your-wordpress-username"
   export WORDPRESS_APP_PASSWORD="your-wordpress-app-password"
   ```

4. **Run the application**
   ```bash
   python scraper.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:4500`

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key for GPT-3.5 access | Yes |
| `WORDPRESS_SITE_URL` | Your WordPress site URL (without trailing slash) | Yes |
| `WORDPRESS_USERNAME` | Your WordPress username | Yes |
| `WORDPRESS_APP_PASSWORD` | WordPress application password (not regular password) | Yes |

### WordPress Setup

1. **Enable REST API**: Ensure your WordPress site has the REST API enabled (default in modern WordPress)
2. **Create Application Password**: 
   - Go to Users → Profile in WordPress admin
   - Scroll to "Application Passwords" section
   - Create a new application password
   - Use this password in the `WORDPRESS_APP_PASSWORD` environment variable

## 📋 Usage Workflow

1. **Access the Web Interface**
   - Navigate to `http://localhost:4500`
   - You'll see the Article Scraper and Rewriter interface

2. **Input Article Details**
   - Enter the URL of the article you want to scrape
   - Select the article type:
     - **Wiki**: For biographical or informational content
     - **News**: For news articles with journalistic style
     - **Web Stories**: For web story format (prompt needs updating)

3. **Process and Publish**
   - Click "Scrape and Rewrite"
   - The application will:
     - Scrape content from the provided URL
     - Rewrite it using AI based on the selected type
     - Automatically publish it as a draft to your WordPress site
   - You'll receive confirmation when the post is successfully created

4. **Review and Publish**
   - Check your WordPress admin dashboard
   - Review the draft post
   - Make any necessary edits
   - Publish when ready

## 🔒 Security Features

- **Environment Variables**: All sensitive credentials are stored in environment variables
- **Draft Publishing**: Posts are created as drafts for review before going live
- **Secure Authentication**: Uses WordPress application passwords instead of regular passwords
- **No Hardcoded Credentials**: All sensitive information has been removed from the source code

## 🎨 User Experience Features

- **Clean Interface**: Minimal, Bootstrap-styled design
- **Responsive Layout**: Works on desktop and mobile devices
- **Clear Feedback**: Success/error messages for all operations
- **Type-Specific Processing**: Different AI prompts for different content types

## 🚀 Future Enhancements

- Complete Web Stories prompt implementation
- Add support for multiple WordPress sites
- Implement content preview before publishing
- Add scheduling functionality for posts
- Include image scraping and processing
- Add content quality scoring
- Implement user authentication and multi-user support

## 🐛 Troubleshooting

### Common Issues

1. **OpenAI API Errors**
   - Ensure your API key is valid and has sufficient credits
   - Check that the key is properly set in environment variables

2. **WordPress Connection Issues**
   - Verify your WordPress site URL is correct
   - Ensure REST API is enabled on your WordPress site
   - Check that your application password is correctly generated

3. **Scraping Failures**
   - Some websites may block scraping attempts
   - Ensure the target URL is accessible
   - Check if the website structure matches expected HTML elements

## 📄 License

This project is intended for educational and personal use. Please ensure you comply with the terms of service of any websites you scrape and respect copyright laws.

## ⚠️ Disclaimer

This tool is designed for content inspiration and should be used responsibly. Always review and edit AI-generated content before publishing. Ensure you have permission to scrape content from target websites and comply with their terms of service.