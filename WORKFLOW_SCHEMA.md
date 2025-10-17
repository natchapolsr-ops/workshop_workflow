# Workflow Schema Documentation

## YAML Structure

A workflow is defined in YAML with the following structure:

```yaml
name: "Workflow Name"
description: "What this workflow does"

inputs:
  variable1: value1
  variable2: value2

steps:
  - name: "Step Name"
    type: step_type
    # step-specific parameters
    output: output_variable_name
```

## Step Types

### 1. ai_task

Execute an AI task.

**Parameters:**
- `task` (required): The AI task to perform
- `input` (required): Input data for the task
- `output` (optional): Variable name to store the result

**Example:**
```yaml
- name: "Analyze sentiment"
  type: ai_task
  task: "sentiment_analysis"
  input: "$customer_message"
  output: sentiment
```

**Supported AI Tasks:**
- `sentiment_analysis`: Analyze sentiment of text
- `extract_order_number`: Extract order numbers from text
- `generate_support_response`: Generate customer support responses
- `lead_scoring`: Score sales leads
- `content_safety_check`: Check content for safety
- `extract_requirements`: Extract requirements from text
- `estimate_company_size`: Estimate company size
- `generate_email`: Generate personalized emails
- `content_categorization`: Categorize content

### 2. data_transform

Transform data.

**Parameters:**
- `operation` (required): The transformation operation
- `input` (required): Input data
- `output` (optional): Variable name to store the result

**Example:**
```yaml
- name: "Convert to uppercase"
  type: data_transform
  operation: "uppercase"
  input: "$text"
  output: upper_text
```

**Supported Operations:**
- `uppercase`: Convert to uppercase
- `lowercase`: Convert to lowercase
- `count`: Count characters

### 3. api_call

Make an API call.

**Parameters:**
- `url` (required): The API endpoint URL
- `method` (required): HTTP method (GET, POST, PUT, DELETE)
- `output` (optional): Variable name to store the result

**Example:**
```yaml
- name: "Create ticket"
  type: api_call
  url: "https://api.example.com/tickets"
  method: "POST"
  output: ticket_result
```

### 4. condition

Execute conditional logic.

**Parameters:**
- `condition` (required): Boolean expression
- `then` (optional): Steps to execute if condition is true
- `else` (optional): Steps to execute if condition is false

**Example:**
```yaml
- name: "Check priority"
  type: condition
  condition: "True"
  then:
    - name: "High priority action"
      type: log
      message: "High priority"
  else:
    - name: "Normal priority action"
      type: log
      message: "Normal priority"
```

### 5. log

Log a message.

**Parameters:**
- `message` (required): Message to log

**Example:**
```yaml
- name: "Log status"
  type: log
  message: "Processing customer $customer_id"
```

## Variables

Use `$variable_name` to reference variables from:
- Workflow inputs
- Previous step outputs

**Example:**
```yaml
inputs:
  name: "John"

steps:
  - name: "Process"
    type: ai_task
    task: "generate_email"
    input: "$name"
    output: email
  
  - name: "Log"
    type: log
    message: "Generated email: $email"
```

## Best Practices

1. **Clear naming**: Use descriptive names for workflows and steps
2. **Outputs**: Always specify output names for steps that produce results you'll use later
3. **Variables**: Use variables to pass data between steps
4. **Comments**: Add descriptions to explain complex workflows
5. **Modularity**: Break complex processes into multiple smaller workflows
