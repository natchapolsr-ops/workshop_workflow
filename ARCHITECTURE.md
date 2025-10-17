# System Architecture (สถาปัตยกรรมระบบ)

## Overview

The AI Workflow System is a simple, low-code solution for creating and executing AI-powered business process workflows using YAML configuration files.

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                       │
│              (YAML Workflow Definition)                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Workflow Engine (Python)                   │
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Workflow Parser & Executor                      │  │
│  │  - Load YAML definitions                         │  │
│  │  - Parse workflow steps                          │  │
│  │  - Execute steps sequentially                    │  │
│  │  - Manage context & variables                    │  │
│  └──────────────────────────────────────────────────┘  │
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Step Executors                                  │  │
│  │  ┌───────────┐ ┌──────────┐ ┌─────────────┐    │  │
│  │  │ AI Task   │ │ Data     │ │ API Call    │    │  │
│  │  │ Executor  │ │Transform │ │ Executor    │    │  │
│  │  └───────────┘ └──────────┘ └─────────────┘    │  │
│  │  ┌───────────┐ ┌──────────┐                    │  │
│  │  │ Condition │ │ Log      │                    │  │
│  │  │ Executor  │ │ Executor │                    │  │
│  │  └───────────┘ └──────────┘                    │  │
│  └──────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              External Integrations                      │
│                                                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐            │
│  │ AI APIs  │  │ Business │  │ Database │            │
│  │ (Future) │  │ Systems  │  │ Systems  │            │
│  └──────────┘  └──────────┘  └──────────┘            │
└─────────────────────────────────────────────────────────┘
```

## Components

### 1. YAML Workflow Definition
- **Purpose**: Define workflows without coding
- **Format**: YAML files with structured steps
- **Location**: `examples/` directory
- **Features**: 
  - Input variables
  - Sequential step execution
  - Output capture
  - Variable substitution

### 2. Workflow Engine
- **File**: `workflow_engine.py`
- **Purpose**: Parse and execute workflows
- **Key Classes**:
  - `WorkflowEngine`: Main execution engine
- **Key Methods**:
  - `load_workflow()`: Load YAML file
  - `execute_workflow()`: Run complete workflow
  - `execute_step()`: Run individual steps
  - `resolve_value()`: Handle variable substitution

### 3. Step Executors
Each step type has its own executor:

- **AI Task Executor**: Process AI tasks (simulated)
- **Data Transform Executor**: Transform data
- **API Call Executor**: Make HTTP calls (simulated)
- **Condition Executor**: Handle conditional logic
- **Log Executor**: Output messages

## Data Flow

```
Input Variables
      │
      ▼
┌──────────────┐
│   Context    │◄──────────────┐
│   Storage    │               │
└──────┬───────┘               │
       │                       │
       ▼                       │
  Execute Step 1  ─────────────┤
       │                       │
       ▼                       │
  Execute Step 2  ─────────────┤
       │                       │
       ▼                       │
  Execute Step N  ─────────────┤
       │                       │
       ▼                       │
┌──────────────┐               │
│   Results    │───────────────┘
│   Storage    │
└──────────────┘
       │
       ▼
  Final Output
```

## Extensibility

The system is designed to be easily extended:

1. **Add New Step Types**: Create new executor methods
2. **Integrate Real AI Services**: Replace simulated AI with actual API calls
3. **Add Authentication**: Implement auth for API calls
4. **Error Handling**: Add retry logic and error recovery
5. **Parallel Execution**: Support concurrent step execution

## Example Use Cases

### 1. Customer Support Automation
```
Customer Message → AI Sentiment Analysis → Extract Info → 
Generate Response → Update CRM → Send Email
```

### 2. Sales Lead Processing
```
Lead Info → AI Qualification → Score Lead → 
Route to Sales Team → Generate Welcome Email → Update CRM
```

### 3. Content Moderation
```
User Content → Safety Check → Sentiment Analysis → 
Categorization → Update Status → Log Results
```

## Technology Stack

- **Language**: Python 3.x
- **Configuration**: YAML
- **Dependencies**: PyYAML
- **Design Pattern**: Strategy Pattern (for step executors)

## Future Enhancements

1. **Real AI Integration**: 
   - OpenAI API
   - Azure Cognitive Services
   - Google Cloud AI

2. **Advanced Features**:
   - Parallel step execution
   - Loop support
   - Error handling & retries
   - Webhook triggers
   - Scheduled execution

3. **UI Dashboard**:
   - Visual workflow builder
   - Execution monitoring
   - Analytics & reporting

4. **Storage**:
   - Database integration
   - Workflow history
   - Audit logs

## Security Considerations

- Input validation
- Secure credential storage
- API authentication
- Rate limiting
- Error message sanitization
