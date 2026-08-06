# ReadMe Generator

An AI-powered web application designed to automatically generate clean, structured, and professional `README.md` files for your GitHub repositories.

## 🚀 Features

- **Automated Generation:** Fast and effective generation of project documentation.
- **AI-Powered:** Utilizes the Google Gemini API to structure clear and descriptive project information.
- **GitHub Ready:** Produces standardized Markdown output optimized for GitHub repositories.
- **Simple UI:** Intuitive interface built with HTML, CSS, and JavaScript for ease of use.

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **API / AI Model:** Google Gemini API (gemini-3.6-flash)

## 📋 Prerequisites

Before running the project, ensure you have the following installed:
- Python 3.8+
- `pip` (Python package manager)
- A Google Gemini API Key ([Get an API Key](https://aistudio.google.com/))

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/readme-generator.git
   cd readme-generator
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your environment variables:**
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

5. **Run the Flask application:**
   ```bash
   python app.py
   ```

6. **Access the application:**
   Open your browser and go to `http://127.0.0.1:5000`

## 💡 Usage

1. Enter your project title.
2. Specify the tech stack used.
3. List the key features of your project.
4. Click **Generate** to receive a structured `README.md` content.
5. Copy the generated Markdown and paste it into your repository's `README.md` file.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
