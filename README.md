# 🍽️ AI Restaurant Name Generator

An AI-powered restaurant name and menu generator built using **LangChain**, **Google Gemini 2.5 Flash Lite**, and **Streamlit**.

The application generates a unique restaurant name based on a selected country's cuisine and then creates a list of delicious menu items using a sequential LangChain pipeline.

---

## 🚀 Features

- 🌍 Select cuisine from multiple countries
- 🤖 Generate a creative restaurant name using Gemini AI
- 🍕 Automatically generate 10–15 menu items
- 🔗 Built using LangChain Expression Language (LCEL)
- 🎨 Simple and interactive Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini 2.5 Flash Lite
- LangChain Core
- Prompt Engineering

---


---

## ⚙️ How It Works

### Step 1
The user selects a country's cuisine from the sidebar.

⬇️

### Step 2
LangChain sends a prompt to Gemini asking it to generate a fancy restaurant name.

⬇️

### Step 3
The generated restaurant name is passed to another prompt.

⬇️

### Step 4
Gemini generates 10–15 menu items for that restaurant.

⬇️

### Step 5
The results are displayed in the Streamlit web application.

---

## 🧠 LangChain Workflow

```
Cuisine
   │
   ▼
Prompt Template
   │
   ▼
Gemini LLM
   │
   ▼
Restaurant Name
   │
   ▼
Prompt Template
   │
   ▼
Gemini LLM
   │
   ▼
Menu Items
```

---

## 📸 Demo

### Example Input

```
Cuisine: India
```

### Example Output

```
Restaurant Name:
Royal Spice Palace

Menu:
• Butter Chicken
• Paneer Tikka
• Garlic Naan
• Chicken Biryani
• Masala Dosa
• Dal Makhani
• Palak Paneer
• Tandoori Chicken
• Mango Lassi
• Gulab Jamun
```

---

## 💡 Key Concepts Used

- Prompt Templates
- Sequential Chains
- RunnableLambda
- RunnablePassthrough
- Output Parsers
- LCEL (LangChain Expression Language)
- Streamlit Components

---

## 🔧 Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/Restaurant-Name-Generator.git

cd Restaurant-Name-Generator
```

### Create virtual environment

```bash
python -m venv venv
```

Activate it

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `secretkey.py` file:

```python
API_KEY = "YOUR_GOOGLE_GEMINI_API_KEY"
```

Or preferably use a `.env` file:

```
GOOGLE_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📚 Future Improvements

- Add restaurant logo generation using AI
- Save generated menus
- Download menu as PDF
- Support multiple languages
- Add restaurant descriptions
- Deploy using Streamlit Community Cloud

---


---

## 👨‍💻 Author

**M Sarwar**

- Python Developer
- Machine Learning Enthusiast
- Generative AI & LLM Learner

If you found this project useful, don't forget to ⭐ the repository!
