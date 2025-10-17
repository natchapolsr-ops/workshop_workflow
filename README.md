# AI Workflow System (ระบบ AI Workflows)

ระบบสร้าง AI workflows แบบง่ายๆ โดยไม่ต้องเขียนโค้ดมาก เชื่อมต่อ AI กับ business processes ของคุณ

A simple, low-code AI workflow system that connects AI with business processes.

## ✨ Features (คุณสมบัติ)

- **ไม่ต้องเขียนโค้ดมาก (Low-Code)**: สร้าง workflows ด้วย YAML แบบง่ายๆ
- **เชื่อมต่อ AI**: รองรับ AI tasks หลากหลาย (sentiment analysis, text extraction, content generation)
- **Business Process Integration**: เชื่อมต่อกับ APIs และระบบงานต่างๆ
- **Flexible**: รองรับ conditions, data transformations, และ API calls
- **Ready-to-Use Examples**: มี workflow templates พร้อมใช้งาน

## 🚀 Quick Start (เริ่มต้นใช้งาน)

### Installation (การติดตั้ง)

1. Clone repository:
```bash
git clone https://github.com/natchapolsr-ops/workshop_workflow.git
cd workshop_workflow
```

2. Install dependencies:
```bash
pip install pyyaml
```

### Running a Workflow (รัน workflow)

```bash
python workflow_engine.py examples/simple_workflow.yaml
```

## 📝 Creating Workflows (สร้าง Workflows)

### Workflow Structure (โครงสร้าง Workflow)

สร้างไฟล์ YAML ด้วยโครงสร้างง่ายๆ:

```yaml
name: "My Workflow"
description: "Description of what this workflow does"

inputs:
  variable_name: "value"

steps:
  - name: "Step 1"
    type: ai_task
    task: "task_name"
    input: "$variable_name"
    output: result
```

### Supported Step Types (ประเภท Steps ที่รองรับ)

#### 1. AI Task
ใช้ AI ในการประมวลผลข้อมูล:

```yaml
- name: "Analyze sentiment"
  type: ai_task
  task: "sentiment_analysis"
  input: "$customer_message"
  output: sentiment_result
```

**AI Tasks รองรับ:**
- `sentiment_analysis` - วิเคราะห์ความรู้สึก
- `extract_order_number` - ดึงข้อมูล order number
- `generate_support_response` - สร้างคำตอบอัตโนมัติ
- `lead_scoring` - ให้คะแนนลูกค้าเป้าหมาย
- `content_safety_check` - ตรวจสอบเนื้อหา

#### 2. Data Transform
แปลงข้อมูล:

```yaml
- name: "Convert to uppercase"
  type: data_transform
  operation: "uppercase"
  input: "$text"
  output: uppercase_text
```

**Operations:**
- `uppercase` - แปลงเป็นตัวพิมพ์ใหญ่
- `lowercase` - แปลงเป็นตัวพิมพ์เล็ก
- `count` - นับจำนวนตัวอักษร

#### 3. API Call
เรียก API ภายนอก:

```yaml
- name: "Call CRM API"
  type: api_call
  url: "https://api.example.com/endpoint"
  method: "POST"
  output: api_result
```

#### 4. Condition
ตรรกะแบบมีเงื่อนไข:

```yaml
- name: "Check condition"
  type: condition
  condition: "True"
  then:
    - name: "Do this if true"
      type: log
      message: "Condition met"
  else:
    - name: "Do this if false"
      type: log
      message: "Condition not met"
```

#### 5. Log
บันทึกข้อความ:

```yaml
- name: "Log message"
  type: log
  message: "Processing complete for $customer_id"
```

### Variables (ตัวแปร)

ใช้ `$variable_name` เพื่ออ้างอิงค่าจาก inputs หรือ outputs ของ steps ก่อนหน้า:

```yaml
inputs:
  customer_name: "John"

steps:
  - name: "Greet"
    type: log
    message: "Hello $customer_name"
```

## 📚 Example Workflows

### 1. Customer Support (ระบบสนับสนุนลูกค้า)
```bash
python workflow_engine.py examples/customer_support.yaml
```

อัตโนมัติการตอบคำถามลูกค้า:
- วิเคราะห์ความรู้สึกของลูกค้า
- ดึงข้อมูล order number
- สร้างคำตอบอัตโนมัติด้วย AI
- บันทึกใน CRM system

### 2. Sales Lead Qualification (คัดกรองลูกค้าเป้าหมาย)
```bash
python workflow_engine.py examples/sales_qualification.yaml
```

คัดกรองและจัดการ leads อัตโนมัติ:
- ดึงข้อมูลความต้องการ
- ให้คะแนนคุณภาพของ lead
- มอบหมายให้ sales team
- สร้างอีเมลต้อนรับ

### 3. Content Moderation (ตรวจสอบเนื้อหา)
```bash
python workflow_engine.py examples/content_moderation.yaml
```

ตรวจสอบเนื้อหาอัตโนมัติ:
- ตรวจสอบความปลอดภัยของเนื้อหา
- วิเคราะห์ sentiment
- จัดหมวดหมู่เนื้อหา
- อัพเดทสถานะ

### 4. Simple Data Processing (ประมวลผลข้อมูลพื้นฐาน)
```bash
python workflow_engine.py examples/simple_workflow.yaml
```

ตัวอย่างพื้นฐานสำหรับเริ่มต้น

## 🎯 Use Cases (กรณีการใช้งาน)

1. **Customer Service Automation** - ตอบคำถามลูกค้าอัตโนมัติ
2. **Sales Process Automation** - จัดการ leads และ opportunities
3. **Content Management** - ตรวจสอบและจัดการเนื้อหา
4. **Data Processing** - ประมวลผลและแปลงข้อมูล
5. **Business Process Integration** - เชื่อมต่อระบบต่างๆ

## 🔧 Advanced Usage

### Creating Custom Workflows

1. Create a new YAML file in `examples/` directory
2. Define your workflow structure
3. Use available step types
4. Run with: `python workflow_engine.py examples/your_workflow.yaml`

### Extending the Engine

The workflow engine can be extended by:
- Adding new step types in `workflow_engine.py`
- Integrating real AI services (OpenAI, Azure AI, etc.)
- Adding authentication for API calls
- Implementing error handling and retries

## 📖 Documentation

- **Workflow Schema**: YAML-based definition format
- **Step Types**: ai_task, data_transform, api_call, condition, log
- **Variables**: Use `$variable_name` for dynamic values
- **Outputs**: Store step results for use in later steps

## 🤝 Contributing

สนับสนุนและยินดีรับ contributions! สามารถ:
- เพิ่ม workflow examples ใหม่
- ปรับปรุง workflow engine
- เพิ่ม step types ใหม่
- แก้ไข documentation

## 📄 License

This project is open source and available for workshop and educational purposes.

## 🌟 Benefits (ประโยชน์)

- **ประหยัดเวลา**: ไม่ต้องเขียนโค้ดซ้ำๆ
- **ใช้งานง่าย**: แค่ปรับ YAML ก็สร้าง workflow ได้
- **ยืดหยุ่น**: ปรับแต่งได้ตามต้องการ
- **เชื่อมต่อได้**: ใช้กับระบบงานที่มีอยู่แล้ว

## 💡 Tips

- เริ่มจาก `simple_workflow.yaml` เพื่อเรียนรู้พื้นฐาน
- ดู examples อื่นๆ เพื่อเข้าใจรูปแบบการใช้งาน
- ปรับแต่ง inputs ตามข้อมูลของคุณ
- ใช้ variables เพื่อเชื่อมต่อ steps