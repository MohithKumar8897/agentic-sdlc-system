# 🏗️ Architecture Documentation

## System Overview

The Agentic SDLC System is a multi-agent AI system that automates the software testing lifecycle from Business Requirements to Test Data generation. It uses **LangGraph** for workflow orchestration and **Google Gemini** as the LLM.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     User Input (BRD)                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   LangGraph Workflow                        │
│                                                             │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐ │
│  │  BRD Agent   │───▶│TestCase Agent│───▶│TestData Agent│ │
│  │              │    │              │    │              │ │
│  │ • Analyzes   │    │ • Creates    │    │ • Generates  │ │
│  │   BRD        │    │   detailed   │    │   realistic  │ │
│  │ • Generates  │    │   test cases │    │   test data  │ │
│  │   scenarios  │    │ • Step-by-   │    │ • Multiple   │ │
│  │   (3 pos,    │    │   step       │    │   variations │ │
│  │    2 neg)    │    │   instructions│   │ • JSON format│ │
│  └──────────────┘    └──────────────┘    └──────────────┘ │
│         │                    │                    │        │
└─────────┼────────────────────┼────────────────────┼────────┘
          │                    │                    │
          ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────────┐
│                    Output Storage                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ output/brd/  │  │output/test_  │  │output/test_  │     │
│  │              │  │    cases/    │  │    data/     │     │
│  │scenarios.json│  │*.json files  │  │*.json files  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. State Management (`src/graph/state.py`)

**Purpose**: Manages the workflow state across all agents.

**Key Components**:
- `SDLCState`: TypedDict defining the state structure
- `ScenarioType`: Constants for scenario types (positive/negative)

**State Fields**:
```python
{
    "brd_input": str,              # Input BRD content
    "scenarios": List[Dict],       # Generated scenarios
    "test_cases": Dict[str, Dict], # Test cases by scenario ID
    "test_data": Dict[str, List],  # Test data by scenario ID
    "current_scenario": str,       # Current processing scenario
    "errors": List[str],           # Error tracking
    "output_files": Dict[str, str] # Generated file paths
}
```

### 2. BRD Agent (`src/agents/brd_agent.py`)

**Purpose**: Analyzes Business Requirements and generates test scenarios.

**Responsibilities**:
- Parse and understand BRD content
- Generate exactly 3 positive scenarios (happy paths)
- Generate exactly 2 negative scenarios (error cases)
- Save scenarios to JSON

**Output Format**:
```json
{
  "scenario_id": "POS-001",
  "scenario_type": "positive",
  "title": "Scenario title",
  "description": "Detailed description",
  "preconditions": ["condition1", "condition2"],
  "expected_outcome": "Expected result"
}
```

**LLM Configuration**:
- Model: Gemini Pro
- Temperature: 0.7 (balanced creativity)
- Max Tokens: 2048

### 3. Test Case Agent (`src/agents/testcase_agent.py`)

**Purpose**: Creates detailed test cases from scenarios.

**Responsibilities**:
- Generate ONE comprehensive test case per scenario
- Include step-by-step instructions
- Define expected results
- Specify test data requirements
- Save individual and combined test cases

**Output Format**:
```json
{
  "test_case_id": "TC-POS-001",
  "scenario_id": "POS-001",
  "test_case_title": "Test case title",
  "objective": "What this validates",
  "preconditions": ["setup1", "setup2"],
  "test_steps": [
    {
      "step_number": 1,
      "action": "What to do",
      "expected_result": "What should happen"
    }
  ],
  "test_data_requirements": "Data needed",
  "expected_result": "Overall outcome",
  "priority": "High/Medium/Low",
  "test_type": "Functional/Integration/etc"
}
```

### 4. Test Data Agent (`src/agents/testdata_agent.py`)

**Purpose**: Generates realistic test data for test cases.

**Responsibilities**:
- Create multiple data variations (3-5 sets per test case)
- Include valid data for positive scenarios
- Include invalid/edge case data for negative scenarios
- Generate boundary values
- Save in JSON format

**Output Format**:
```json
[
  {
    "data_set_id": "DS-001",
    "description": "What this data tests",
    "input_data": {
      "field1": "value1",
      "field2": "value2"
    },
    "expected_output": "Expected result",
    "notes": "Special considerations"
  }
]
```

### 5. Workflow Orchestration (`src/graph/workflow.py`)

**Purpose**: Orchestrates the execution of all agents using LangGraph.

**Workflow Steps**:
1. **Initialize State**: Create initial state with BRD input
2. **Generate Scenarios**: BRD Agent processes BRD
3. **Generate Test Cases**: Test Case Agent creates test cases
4. **Generate Test Data**: Test Data Agent creates test data
5. **Complete**: Return final state with all artifacts

**Graph Structure**:
```python
START → generate_scenarios → generate_test_cases → generate_test_data → END
```

**Error Handling**:
- Each agent catches and logs errors
- Errors stored in state for reporting
- Workflow continues even if individual steps fail

### 6. Configuration (`src/config/settings.py`)

**Purpose**: Centralized configuration management.

**Key Settings**:
- Google API credentials
- Model parameters (temperature, max tokens)
- Output directory paths
- Scenario counts (3 positive, 2 negative)

**Environment Variables**:
```
GOOGLE_API_KEY=<your_key>
GEMINI_MODEL=gemini-pro
TEMPERATURE=0.7
MAX_TOKENS=2048
```

## Data Flow

```
1. User provides BRD
   ↓
2. BRD saved to output/brd/input_brd.txt
   ↓
3. BRD Agent analyzes and generates scenarios
   ↓
4. Scenarios saved to output/brd/scenarios.json
   ↓
5. Test Case Agent processes each scenario
   ↓
6. Test cases saved to output/test_cases/*.json
   ↓
7. Test Data Agent generates data for each test case
   ↓
8. Test data saved to output/test_data/*.json
   ↓
9. Summary report displayed to user
```

## Technology Stack

### Core Technologies
- **Python 3.8+**: Programming language
- **LangChain**: LLM framework
- **LangGraph**: Workflow orchestration
- **Google Gemini**: Large Language Model

### Key Libraries
- `langchain`: LLM integration
- `langchain-google-genai`: Gemini integration
- `langgraph`: State graph workflow
- `python-dotenv`: Environment management
- `pydantic`: Data validation
- `colorama`: Terminal colors

## Design Patterns

### 1. Agent Pattern
Each agent is a specialized component with a single responsibility:
- BRD Agent: Scenario generation
- Test Case Agent: Test case creation
- Test Data Agent: Data generation

### 2. State Machine Pattern
LangGraph manages state transitions through the workflow:
- Immutable state updates
- Clear state transitions
- Error state handling

### 3. Chain of Responsibility
Agents process data sequentially:
- Each agent adds to the state
- Output of one agent is input to next
- Independent agent operation

### 4. Factory Pattern
Agents create structured outputs:
- Consistent JSON formats
- Validated data structures
- Reusable templates

## Scalability Considerations

### Current Limitations
- Sequential processing (one scenario at a time)
- Single LLM provider (Gemini)
- In-memory state management

### Future Enhancements
- Parallel scenario processing
- Multi-LLM support (fallback providers)
- Database state persistence
- Streaming output
- Web UI interface
- API endpoints

## Security Considerations

### API Key Management
- Keys stored in `.env` file (not in code)
- `.env` excluded from version control
- Environment variable validation

### Data Privacy
- No data sent to external services except Gemini API
- Local file storage
- No logging of sensitive data

## Performance

### Expected Performance
- BRD Analysis: 10-30 seconds
- Test Case Generation: 5-15 seconds per scenario
- Test Data Generation: 5-10 seconds per test case
- Total Time: 2-5 minutes for complete workflow

### Optimization Opportunities
- Batch API calls
- Parallel agent execution
- Response caching
- Prompt optimization

## Error Handling

### Error Types
1. **Configuration Errors**: Missing API key, invalid settings
2. **API Errors**: Rate limits, network issues
3. **Parsing Errors**: Invalid JSON from LLM
4. **File I/O Errors**: Permission issues, disk space

### Error Recovery
- Graceful degradation
- Error logging to state
- Partial results saved
- User-friendly error messages

## Testing Strategy

### Unit Tests
- Individual agent functionality
- State management
- Configuration validation

### Integration Tests
- Complete workflow execution
- Agent interaction
- File output validation

### End-to-End Tests
- Sample BRD processing
- Output verification
- Error scenario handling

## Maintenance

### Code Organization
- Modular agent design
- Clear separation of concerns
- Comprehensive documentation
- Type hints throughout

### Monitoring
- Console output with progress indicators
- Error tracking in state
- File output verification
- Summary reporting

## Future Roadmap

1. **Phase 1** (Current): Core functionality
2. **Phase 2**: Web UI with Gradio/Streamlit
3. **Phase 3**: API endpoints (FastAPI)
4. **Phase 4**: Database integration
5. **Phase 5**: Multi-LLM support
6. **Phase 6**: Advanced analytics and reporting

---

**Last Updated**: 2026-01-27
**Version**: 1.0.0