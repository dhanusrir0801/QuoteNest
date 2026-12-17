# QuoteNest – A Little Inspiration Can Change Your Entire Day ✨

QuoteNest is an editorial-inspired quote generator and history tracker designed to bring daily inspiration to users. Built using Python Flask, SQLite, HTML5, CSS3, and Vanilla JavaScript, it fetches random motivational quotes from an external API and stores recently fetched quotes for users to revisit.

With its elegant interface, persistent quote history, and smooth interactions, QuoteNest makes discovering and saving inspirational thoughts simple and enjoyable.

## 🌟 Features

### 1. Random Quote Generation
- Fetches random inspirational quotes from the DummyJSON API.
- Displays a new quote with a simple button click.
- Retrieves quotes through a Flask backend.

### 2. Persistent Quote History
- Stores fetched quotes in an SQLite database.
- Automatically creates the database and required table.
- Maintains the latest 10 unique quotes.
- Displays recently fetched quotes in descending order of fetch time.
- Prevents duplicate quote entries.

### 3. API Integration
- Uses Python Requests to communicate with the DummyJSON API.
- Implements a 5-second request timeout.
- Handles network failures and HTTP errors gracefully.
- Provides user-friendly error messages.

### 4. Responsive User Interface
- Editorial-inspired SaaS design.
- Warm cream and off-white backgrounds.
- Deep navy typography with orange and golden accents.
- Responsive layouts for desktop, tablet, and mobile devices.

### 5. Improved User Experience
- Loading indicators while fetching quotes.
- Button lockout during active requests.
- Friendly duplicate and error notifications.
- Safe DOM rendering using JavaScript `textContent`.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Backend programming |
| Flask | Web application framework |
| Requests | External API communication |
| SQLite3 | Persistent quote storage |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| Fetch API | Frontend-backend communication |
| Google Fonts | Fraunces and Plus Jakarta Sans |

## 🔗 API Integration

QuoteNest uses the DummyJSON Random Quotes API to retrieve inspirational quotes.

**API Endpoint:**

`https://dummyjson.com/quotes/random`

The Flask backend sends requests to the API using Python Requests. Retrieved quotes are checked for duplicates before being stored in the SQLite database.

API Reference: https://dummyjson.com/docs/quotes

## 📂 Project Structure

```text
QuoteNest/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── quotes.db
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── screenshots/
    └── quotenest-home.png
```

## ⚙️ Installation and Setup

Follow these steps to run QuoteNest on your local machine.

### Prerequisites

- Python 3 installed
- Visual Studio Code (recommended)
- Git installed

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd QuoteNest
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```cmd
venv\Scripts\activate
```

### Step 5: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open the Application

Open your browser and visit:

`http://127.0.0.1:5000`

The application will automatically initialize its SQLite database when configured to do so by the backend.

## 🗄️ Database Design

QuoteNest uses SQLite3 to store quote history.

**Database:** `quotes.db`

**Table:** `quotes`

The database stores:

- Quote ID
- Quote text
- Author
- Fetch timestamp

The application prevents duplicate quote text entries and retrieves the latest 10 quotes based on their fetch timestamp.

## 📸 Screenshots

### QuoteNest – Home Page

![QuoteNest Home Page](screenshots/quotenest-home.png)

*Replace the image path above with the exact screenshot filename you use.*

## 🔮 Future Enhancements

- Add favorite quotes functionality.
- Introduce quote categories such as motivation, success, life, and happiness.
- Allow users to copy quotes to the clipboard.
- Add social media sharing options.
- Provide a daily quote notification.
- Add user authentication and personalized quote collections.
- Introduce dark mode.

## 🎯 Project Objectives

- Understand full-stack web application development.
- Learn Flask backend development.
- Practice external API integration using Python Requests.
- Implement persistent storage using SQLite.
- Improve frontend and backend communication.
- Develop responsive and user-friendly interfaces.

## 👩‍💻 Author

**Dhanusri R.**

GitHub: [dhanusrir0801](https://github.com/dhanusrir0801)

## 📄 License

This project is developed for educational and learning purposes.