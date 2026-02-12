# 🚀 Setup Guide - Agentic SDLC System

This guide will help you set up and run the Agentic SDLC System on your machine.

## 📋 Prerequisites

Before you begin, ensure you have:

1. **Python 3.8 or higher** installed
   - Check: `python --version`
   - Download from: https://www.python.org/downloads/

2. **pip** (Python package installer)
   - Usually comes with Python
   - Check: `pip --version`

3. **Google Gemini API Key**
   - Get it from: https://makersuite.google.com/app/apikey

## 🔧 Installation Steps

### Step 1: Get Your Google API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the generated API key (you'll need it in Step 3)

### Step 2: Install Dependencies

Open a terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- LangChain and LangGraph
- Google Generative AI SDK
- Python-dotenv
- Colorama (for colored output)

### Step 3: Configure Environment Variables

1. Copy the example environment file:
   ```bash
   # Windows
   copy .env.example .env
   
   # Linux/Mac
   cp .env.example .env
   ```

2. Open `.env` in a text editor

3. Replace `your_google_api_key_here` with your actual API key:
   ```
   GOOGLE_API_KEY=AIzaSyC...your_actual_key_here
   GEMINI_MODEL=gemini-pro
   TEMPERATURE=0.7
   MAX_TOKENS=2048
   ```

4. Save the file

### Step 4: Verify Setup

Run a quick test to ensure everything is configured correctly:

```bash
python -c "from src.config.settings import settings; settings.validate(); print('✅ Setup successful!')"
```

If you see "✅ Setup successful!", you're ready to go!

## 🎯 Running the System

### Option 1: Using the Run Script (Recommended for Windows)

Simply double-click `run.bat` or run:
```bash
run.bat
```

This will:
- Create a virtual environment (if needed)
- Install dependencies
- Run the system with the sample BRD

### Option 2: Direct Python Execution

#### With Sample BRD:
```bash
python main.py
```

#### With Your Own BRD:
```bash
python main.py path/to/your/brd.txt
```

## 📂 Understanding the Output

After running, you'll find generated files in the `output/` directory:

```
output/
├── brd/
│   ├── input_brd.txt          # Your input BRD
│   └── scenarios.json         # Generated scenarios
├── test_cases/
│   ├── testcase_POS-001.json  # Individual test cases
│   ├── testcase_POS-002.json
│   ├── ...
│   └── all_test_cases.json    # All test cases combined
└── test_data/
    ├── testdata_POS-001.json  # Individual test data
    ├── testdata_POS-002.json
    ├── ...
    └── all_test_data.json     # All test data combined
```

## 🔍 Troubleshooting

### Issue: "GOOGLE_API_KEY is required"

**Solution**: Make sure you've created the `.env` file and added your API key.

### Issue: "Import errors" or "Module not found"

**Solution**: Reinstall dependencies:
```bash
pip install -r requirements.txt --upgrade
```

### Issue: "API quota exceeded"

**Solution**: 
- Check your Google Cloud quota limits
- Wait a few minutes and try again
- Consider upgrading your API plan

### Issue: "JSON parsing errors"

**Solution**: 
- The AI sometimes returns malformed JSON
- Try running again (results may vary)
- Check the temperature setting in `.env` (lower = more consistent)

## 🎨 Customization

### Change Number of Scenarios

Edit `src/config/settings.py`:
```python
POSITIVE_SCENARIOS = 3  # Change to desired number
NEGATIVE_SCENARIOS = 2  # Change to desired number
```

### Change AI Model

Edit `.env`:
```
GEMINI_MODEL=gemini-pro  # or gemini-pro-vision, etc.
```

### Adjust AI Creativity

Edit `.env`:
```
TEMPERATURE=0.7  # Lower (0.0-0.5) = more focused, Higher (0.7-1.0) = more creative
```

## 📚 Next Steps

1. **Try with your own BRD**: Create a text file with your requirements
2. **Review the output**: Check the generated scenarios, test cases, and data
3. **Customize**: Adjust settings to match your needs
4. **Integrate**: Use the JSON output in your testing tools

## 🆘 Getting Help

If you encounter issues:

1. Check this guide thoroughly
2. Review the main README.md
3. Check the error messages carefully
4. Ensure your API key is valid and has quota
5. Try with the sample BRD first

## 🎉 Success!

Once you see output like this, you're all set:

```
================================================================================
✅ SDLC Workflow Completed
================================================================================

📊 Summary:
  • Scenarios Generated: 5
  • Test Cases Generated: 5
  • Test Data Sets Generated: 25

📁 Output Files:
  • scenarios: output/brd/scenarios.json
  • test_cases: output/test_cases/all_test_cases.json
  • test_data: output/test_data/all_test_data.json
```

Happy testing! 🚀