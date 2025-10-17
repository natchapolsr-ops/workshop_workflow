# Quick Start Guide (คู่มือเริ่มต้นอย่างรวดเร็ว)

## การใช้งานครั้งแรก (First Time Setup)

### 1. ติดตั้ง Dependencies
```bash
pip install -r requirements.txt
```

### 2. ทดลองรัน Workflow แรก (Run Your First Workflow)
```bash
python workflow_engine.py examples/simple_workflow.yaml
```

คุณจะเห็นผลลัพธ์แบบนี้:
```
Starting workflow: Simple Data Processing Workflow
Description: Basic workflow demonstrating data transformation
--------------------------------------------------

Step 1: Convert to uppercase
  Transform: uppercase
  Input: hello world
  Result: HELLO WORLD

...

Workflow completed successfully!
```

## สร้าง Workflow แรกของคุณ (Create Your First Workflow)

### ขั้นตอนที่ 1: สร้างไฟล์ YAML

สร้างไฟล์ `my_workflow.yaml`:

```yaml
name: "My First Workflow"
description: "This is my first AI workflow"

inputs:
  user_name: "Alice"
  user_message: "Hello AI!"

steps:
  - name: "Greet user"
    type: log
    message: "Processing message from $user_name"
  
  - name: "Analyze message"
    type: ai_task
    task: "sentiment_analysis"
    input: "$user_message"
    output: sentiment
  
  - name: "Show result"
    type: log
    message: "Sentiment analysis complete: $sentiment"
```

### ขั้นตอนที่ 2: รัน Workflow

```bash
python workflow_engine.py my_workflow.yaml
```

## ตัวอย่าง Workflows (Example Workflows)

### 1. Customer Support (ระบบบริการลูกค้า)
```bash
python workflow_engine.py examples/customer_support.yaml
```

**สิ่งที่ workflow นี้ทำ:**
- วิเคราะห์ความรู้สึกของข้อความลูกค้า
- ดึงหมายเลข order ออกมา
- สร้างคำตอบอัตโนมัติ
- บันทึกข้อมูลใน CRM

### 2. Sales Lead Qualification (คัดกรอง Sales Leads)
```bash
python workflow_engine.py examples/sales_qualification.yaml
```

**สิ่งที่ workflow นี้ทำ:**
- วิเคราะห์ความต้องการของลูกค้า
- ให้คะแนน lead
- ประเมินขนาดบริษัท
- มอบหมายให้ sales team

### 3. Content Moderation (ตรวจสอบเนื้อหา)
```bash
python workflow_engine.py examples/content_moderation.yaml
```

**สิ่งที่ workflow นี้ทำ:**
- ตรวจสอบความปลอดภัยของเนื้อหา
- วิเคราะห์ sentiment
- จัดหมวดหมู่เนื้อหา

## ปรับแต่ง Workflows (Customize Workflows)

### เปลี่ยน Input Values

แก้ไขส่วน `inputs` ในไฟล์ YAML:

```yaml
inputs:
  customer_message: "ฉันต้องการความช่วยเหลือ"  # เปลี่ยนข้อความของลูกค้า
  customer_id: "CUST-002"  # เปลี่ยน ID
```

### เพิ่ม Steps ใหม่

เพิ่ม step ในส่วน `steps`:

```yaml
steps:
  # ... existing steps ...
  
  - name: "New step"
    type: log
    message: "This is a new step"
```

## Step Types ที่ใช้บ่อย (Common Step Types)

### 1. AI Task - ใช้ AI ประมวลผล
```yaml
- name: "Analyze text"
  type: ai_task
  task: "sentiment_analysis"
  input: "$text"
  output: result
```

### 2. Data Transform - แปลงข้อมูล
```yaml
- name: "Convert text"
  type: data_transform
  operation: "uppercase"
  input: "$text"
  output: upper_text
```

### 3. API Call - เรียก API
```yaml
- name: "Call API"
  type: api_call
  url: "https://api.example.com/endpoint"
  method: "POST"
  output: api_response
```

### 4. Log - แสดงข้อความ
```yaml
- name: "Show message"
  type: log
  message: "Hello $name"
```

### 5. Condition - เงื่อนไข
```yaml
- name: "Check condition"
  type: condition
  condition: "True"
  then:
    - name: "If true"
      type: log
      message: "Condition is true"
```

## Tips & Tricks

1. **ใช้ Variables**: ใช้ `$variable_name` เพื่ออ้างอิงค่า
2. **เก็บ Output**: ใช้ `output:` เพื่อเก็บผลลัพธ์
3. **Chain Steps**: เชื่อม steps ด้วยการใช้ output จาก step ก่อนหน้า
4. **Test Often**: ทดสอบบ่อยๆ ระหว่างพัฒนา workflow

## Next Steps

1. ดู [README.md](README.md) สำหรับข้อมูลทั้งหมด
2. ดู [WORKFLOW_SCHEMA.md](WORKFLOW_SCHEMA.md) สำหรับ schema details
3. ศึกษา workflows ใน `examples/` folder
4. สร้าง workflow ของคุณเอง!

## ปัญหาที่พบบ่อย (Troubleshooting)

**Q: YAML syntax error**
- ตรวจสอบ indentation (ใช้ spaces ไม่ใช่ tabs)
- ตรวจสอบ colons และ hyphens

**Q: Variable not found**
- ตรวจสอบว่าตั้ง output name ใน step ก่อนหน้าหรือยัง
- ตรวจสอบการสะกด variable name

**Q: Import error**
- รัน `pip install -r requirements.txt`

## การขอความช่วยเหลือ (Get Help)

- อ่าน documentation ในโปรเจ็กต์
- ดู example workflows
- ลองปรับแต่งและทดสอบ
