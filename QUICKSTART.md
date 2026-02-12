# ⚡ Quick Start Guide

Get up and running with the Agentic SDLC System in 5 minutes!

## 🎯 Prerequisites

- Python 3.8+ installed
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

## 🚀 5-Minute Setup

### Step 1: Install Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

### Step 2: Configure API Key (1 minute)

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your Google API key:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

### Step 3: Run the System (3 minutes)

**Option A: Use the sample BRD (Shopping Cart)**
```bash
python main.py
```

**Option B: Use the example BRD (Authentication System)**
```bash
python main.py example_brd.txt
```

**Option C: Use your own BRD**
```bash
python main.py path/to/your/brd.txt
```

## 📊 What You'll Get

After running, check the `output/` folder:

```
output/
├── brd/
│   ├── input_brd.txt          # Your input BRD
│   └── scenarios.json         # 3 positive + 2 negative scenarios
├── test_cases/
│   ├── testcase_POS-001.json  # Detailed test case for scenario 1
│   ├── testcase_POS-002.json  # Detailed test case for scenario 2
│   ├── testcase_POS-003.json  # Detailed test case for scenario 3
│   ├── testcase_NEG-001.json  # Detailed test case for scenario 4
│   ├── testcase_NEG-002.json  # Detailed test case for scenario 5
│   └── all_test_cases.json    # All test cases combined
└── test_data/
    ├── testdata_POS-001.json  # Test data for scenario 1
    ├── testdata_POS-002.json  # Test data for scenario 2
    ├── testdata_POS-003.json  # Test data for scenario 3
    ├── testdata_NEG-001.json  # Test data for scenario 4
    ├── testdata_NEG-002.json  # Test data for scenario 5
    └── all_test_data.json     # All test data combined
```

## 🎨 Example Output

### Scenarios (scenarios.json)
```json
[
  {
    "scenario_id": "POS-001",
    "scenario_type": "positive",
    "title": "Successful User Registration",
    "description": "User successfully registers with valid credentials",
    "preconditions": ["Registration page is accessible", "Email service is available"],
    "expected_outcome": "User account created and verification email sent"
  }
]
```

### Test Case (testcase_POS-001.json)
```json
{
  "test_case_id": "TC-POS-001",
  "scenario_id": "POS-001",
  "test_case_title": "Verify Successful User Registration",
  "objective": "Validate that users can register with valid credentials",
  "test_steps": [
    {
      "step_number": 1,
      "action": "Navigate to registration page",
      "expected_result": "Registration form is displayed"
    }
  ],
  "priority": "High",
  "test_type": "Functional"
}
```

### Test Data (testdata_POS-001.json)
```json
[
  {
    "data_set_id": "DS-001",
    "description": "Valid registration data",
    "input_data": {
      "email": "user@example.com",
      "password": "SecurePass123!",
      "full_name": "John Doe"
    },
    "expected_output": "Registration successful",
    "notes": "Standard valid input"
  }
]
```

## 🔧 Troubleshooting

### "GOOGLE_API_KEY is required"
- Make sure you created the `.env` file
- Check that your API key is correct
- Ensure no extra spaces in the `.env` file

### "Module not found"
```bash
pip install -r requirements.txt --upgrade
```

### "API quota exceeded"
- Wait a few minutes and try again
- Check your Google Cloud quota limits

## 📚 Next Steps

1. ✅ Review the generated scenarios
2. ✅ Examine the test cases
3. ✅ Check the test data
4. ✅ Customize for your needs
5. ✅ Integrate with your testing tools

## 🆘 Need Help?

- 📖 Read the full [README.md](README.md)
- 🏗️ Check [ARCHITECTURE.md](ARCHITECTURE.md) for technical details
- 📋 See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup

## 💡 Tips

- Start with the sample BRD to understand the output format
- Use the example BRD for a more complex scenario
- Adjust temperature in `.env` for more/less creative outputs
- Review and refine the generated content as needed

---

**Ready to automate your testing? Let's go! 🚀**