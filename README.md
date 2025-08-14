# Nutritionist Gen AI 🥑

A Streamlit web app powered by Google’s Gemini 1.5 Flash that provides nutritional insights for food items. Enter a food name via text or upload an image of a meal to receive a health assessment or a detailed nutritional breakdown.

## ✨ Features

- Image Analysis: Upload a photo of a single food item or an entire meal (e.g., a thali). The AI analyzes its contents.
- Text Input: Type the name of a food and get nutritional information.
- Health Summary: Get a quick verdict on whether a meal is generally healthy, with a brief explanation.
- Numerical Breakdown: Generate a detailed nutritional report (calories, macronutrients, and key vitamins/minerals).

## 🔧 Technologies Used

- Python: Core application logic.
- Streamlit: Interactive, user-friendly web UI.
- Google Gemini 1.5 Flash: Multimodal AI for text and image analysis.
- python-dotenv: Securely loads your Google API key from a .env file.
- (Optional) Pillow: Helpful for image preprocessing when needed.

## 🚀 Setup and Installation

Follow these steps to run the app locally.

### 1) Clone the repository (or create the project folder)

```bash
mkdir nutritionist-ai
cd nutritionist-ai
# Or:
# git clone <your-repo-url>
# cd <your-repo-folder>
```

### 2) Create and activate a virtual environment

```bash
python -m venv venv
```

Activate the environment:
- macOS/Linux:
  ```bash
  source venv/bin/activate
  ```
- Windows:
  ```bash
  .\venv\Scripts\activate
  ```

### 3) Install the required libraries

Using pip:
```bash
pip install streamlit google-generativeai python-dotenv
# Optional (for image handling conveniences):
# pip install pillow
```

Or if you have a requirements.txt:
```bash
pip install -r requirements.txt
```

Example requirements.txt:
```
streamlit
google-generativeai
python-dotenv
pillow
```

### 4) Configure your Google API Key

1. Get your API key from Google AI Studio.
2. Create a `.env` file in the project root.
3. Add your key:
   ```
   GOOGLE_API_KEY="YOUR_API_KEY_HERE"
   ```

Keep your .env private and never commit it to version control.

## ▶️ Usage

1. Ensure your virtual environment is active.
2. Run the app:
   ```bash
   streamlit run app.py
   ```
3. In your browser:
   - Use the text input to type a food name (e.g., “grilled paneer wrap”, “dal chawal”).
   - Or upload a meal photo (PNG/JPG).
   - Click:
     - Health Summary for a quick verdict and short explanation.
     - Numerical Breakdown for calories, macros, and key vitamins/minerals.

Tips for best results with images:
- Use clear, well-lit photos.
- Include all items in the frame.
- Avoid heavy filters or extreme angles.

## ⚙️ Configuration Notes

- Model: Defaults to `gemini-1.5-flash` for speed/cost. For more nuanced image understanding, consider `gemini-1.5-pro`.
- Prompting: You can tailor prompts to request specific nutrients (e.g., fiber, sodium) or dietary flags (vegan, gluten-free).

## 🧠 Example Prompts

- “Nutritional breakdown for ‘poha with peanuts’.”
- “Is this meal healthy for someone watching sodium?” (with an image)
- “Estimate calories and macros for ‘butter chicken with naan’.”

## 🛠️ Troubleshooting

- ModuleNotFoundError: Ensure packages are installed in the active virtual environment.
- API errors (401/403): Verify `GOOGLE_API_KEY` is set and has access to the chosen model.
- Large images fail: Resize/compress the image or try a smaller file.
- Empty or vague results: Provide a clearer photo or more specific food description.

## 🔒 Privacy

Your text prompt and uploaded images are sent to the Gemini API for analysis. Avoid uploading sensitive content. Review Google’s data and privacy policies before using with personal or proprietary data.

## 📁 Suggested Project Structure

```
nutritionist-ai/
├─ app.py
├─ requirements.txt
├─ .env                # not committed
└─ README.md
```

## 📝 License

Add your license information here (e.g., MIT, Apache-2.0).

## 🤝 Contributing

PRs and suggestions are welcome! Consider adding:
- Dietary preference toggles (vegan, keto, low-sodium).
- Allergen detection.
- Portion size sliders for more accurate estimates.