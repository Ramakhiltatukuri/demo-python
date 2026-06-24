# 🧮 Math Formula Calculator

A clean, interactive web application built with Streamlit that computes the square of the sum of two numbers based on the algebraic formula: **(a + b)² = a² + 2ab + b²**. 

The app breaks down the calculation step-by-step to provide users with a clear understanding of how the result is derived.

---

## ✨ Features

- **Interactive UI:** A simple and intuitive interface powered by Streamlit.
- **Step-by-Step Breakdown:** Visualizes the math formula and shows the working out instead of just the final answer.
- **Calculation History:** Keeps track of your past calculations in a clean, easily accessible list.
- **Error Handling:** Gracefully handles invalid inputs to ensure a smooth user experience.

---

## 🛠️ Technologies Used

- **Python 3.x**
- **Streamlit** (for the web interface)

---

## 🚀 Getting Started

Follow these steps to get the project up and running on your local machine.

### Prerequisites

Make sure you have Python installed. You can download it from [python.org](https://www.python.org/).

### Installation

1. **Clone the repository** (or navigate to your project directory):
   ```bash
   cd "math_calculator"
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 Usage

To start the application, run the following command in your terminal:

```bash
streamlit run app.py
```

This will spin up a local server. Your default web browser will automatically open the app at `http://localhost:8501`.

**How to Use the App:**
1. Enter a numerical value for **Input A**.
2. Enter a numerical value for **Input B**.
3. Click the **Calculate** button.
4. View the step-by-step breakdown and the final result!
5. View your past calculations in the History section below.

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
