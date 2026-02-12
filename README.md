# Agentic SDLC System

An intelligent, automated Software Development Life Cycle (SDLC) system powered by **LangGraph** and **Google Gemini**. This system transforms Business Requirements Documents (BRD) into comprehensive test scenarios, detailed test cases, and realistic test data.

## 🌟 Features

- **🔍  BRD Analysis**: Automatically analyzes Business Requirements Documents
- **📋 Scenario Generation**: Creates 3 positive and 2 negative test scenarios
- **✅ Test Case Creation**: Generates detailed test cases for each scenario
- **🔢 Test Data Generation**: Creates realistic test data in JSON format
- **🔄 Automated Workflow**: LangGraph orchestrates the entire process
- **🤖 AI-Powered**: Uses Google Gemini for intelligent content generation
- **📁 Organized Output**: Saves all artifacts in structured folders

## 🏗️ Architecture

```
agentic-sdlc-system/
├── src/
│   ├── agents/
│   │   ├── brd_agent.py          # Analyzes BRD and generates scenarios
│   │   ├── testcase_agent.py     # Creates detailed test cases
│   │   └── testdata_agent.py     # Generates test data
│   ├── graph/
│   │   ├── state.py              # State management
│   │   └── workflow.py           # LangGraph workflow orchestration
│   └── config/
│       └── settings.py           # Configuration settings
├── output/
│   ├── brd/                      # BRD and scenarios
│   ├── test_cases/               # Generated test cases
│   └── test_data/                # Generated test data (JSON)
├── main.py                       # Main entry point
├── requirements.txt              # Python dependencies
└── .env                          # Environment variables
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key

### Installation

1. **Clone or download the project**

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**

Copy `.env.example` to `.env` and add your Google API key:
```bash
cp .env.example .env
```

Edit `.env`:
```
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_MODEL=gemini-pro
TEMPERATURE=0.7
MAX_TOKENS=2048
```

### Get Your Google API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key and paste it in your `.env` file

## 📖 Usage

### Run with Sample BRD

```bash
python main.py
```

The system includes a sample BRD for an Online Shopping Cart System.

### Run with Custom BRD

```bash
python main.py path/to/your/brd.txt
```

### Example Output

```
================================================================================
🚀 Starting Agentic SDLC Workflow
================================================================================

🔍 BRD Agent: Analyzing requirements and generating scenarios...
✅ Generated 3 positive and 2 negative scenarios
💾 Scenarios saved to: output/brd/scenarios.json

📋 Test Case Agent: Generating test cases for all scenarios...
📝 Generating test case for: Add Product to Cart - Valid Item
✅ Test case generated: TC-POS-001
💾 Test case saved to: output/test_cases/testcase_POS-001.json
...

🔢 Test Data Agent: Generating test data for all test cases...
🔢 Generating test data for: POS-001
✅ Generated 5 test data sets for POS-001
💾 Test data saved to: output/test_data/testdata_POS-001.json
...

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

## 📂 Output Structure

### 1. Scenarios (output/brd/scenarios.json)

```json
[
  {
    "scenario_id": "POS-001",
    "scenario_type": "positive",
    "title": "Add Product to Cart - Valid Item",
    "description": "User successfully adds an available product to cart",
    "preconditions": ["User is logged in", "Product is in stock"],
    "expected_outcome": "Product added to cart with correct quantity"
  }
]
```

### 2. Test Cases (output/test_cases/)

Each test case includes:
- Test case ID and title
- Objective and preconditions
- Detailed step-by-step instructions
- Expected results
- Priority and test type

### 3. Test Data (output/test_data/)

JSON files containing multiple data sets with:
- Input data variations
- Expected outputs
- Boundary values
- Edge cases

## 🔧 Configuration

Edit `src/config/settings.py` to customize:

- **Scenario counts**: Number of positive/negative scenarios
- **Output directories**: Where files are saved
- **Model parameters**: Temperature, max tokens, etc.

## 🎯 Workflow

The system uses LangGraph to orchestrate three specialized agents:

1. **BRD Agent** 📋
   - Analyzes the Business Requirements Document
   - Generates 3 positive scenarios (happy paths)
   - Generates 2 negative scenarios (error cases)

2. **Test Case Agent** ✅
   - Creates one detailed test case per scenario
   - Includes step-by-step instructions
   - Defines expected results and priorities

3. **Test Data Agent** 🔢
   - Generates realistic test data for each test case
   - Creates multiple data variations
   - Includes valid, invalid, and edge case data

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **LangChain & LangGraph**: For the agent orchestration framework
- **Google Gemini**: For the powerful AI capabilities
- **Python Community**: For the excellent libraries and tools

## 📧 Support

For questions or issues, please open an issue on the project repository.

---

**Made with ❤️ using LangGraph and Google Gemini**