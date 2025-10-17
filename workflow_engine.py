#!/usr/bin/env python3
"""
Simple AI Workflow Engine
A minimal, no-code workflow execution system for AI tasks
"""

import yaml
import json
import sys
from typing import Dict, Any, List
from datetime import datetime


class WorkflowEngine:
    """Execute AI workflows defined in YAML"""
    
    def __init__(self):
        self.context = {}
        self.results = {}
        
    def load_workflow(self, workflow_file: str) -> Dict[str, Any]:
        """Load workflow from YAML file"""
        with open(workflow_file, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def execute_workflow(self, workflow: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a complete workflow"""
        print(f"Starting workflow: {workflow.get('name', 'Unnamed')}")
        print(f"Description: {workflow.get('description', 'No description')}")
        print("-" * 50)
        
        # Initialize context with inputs
        if 'inputs' in workflow:
            self.context.update(workflow['inputs'])
        
        # Execute steps sequentially
        steps = workflow.get('steps', [])
        for i, step in enumerate(steps):
            print(f"\nStep {i+1}: {step.get('name', 'Unnamed step')}")
            self.execute_step(step)
        
        print("\n" + "=" * 50)
        print("Workflow completed successfully!")
        
        return self.results
    
    def execute_step(self, step: Dict[str, Any]) -> Any:
        """Execute a single workflow step"""
        step_type = step.get('type')
        step_name = step.get('name', 'unnamed')
        
        if step_type == 'ai_task':
            result = self.execute_ai_task(step)
        elif step_type == 'data_transform':
            result = self.execute_data_transform(step)
        elif step_type == 'condition':
            result = self.execute_condition(step)
        elif step_type == 'api_call':
            result = self.execute_api_call(step)
        elif step_type == 'log':
            result = self.execute_log(step)
        else:
            print(f"  Unknown step type: {step_type}")
            result = None
        
        # Store result if output name is specified
        if 'output' in step:
            self.results[step['output']] = result
            self.context[step['output']] = result
        
        return result
    
    def execute_ai_task(self, step: Dict[str, Any]) -> str:
        """Execute AI task (simulated)"""
        task = step.get('task', '')
        input_data = self.resolve_value(step.get('input', ''))
        
        print(f"  AI Task: {task}")
        print(f"  Input: {input_data}")
        
        # Simulate AI processing
        result = f"AI processed: {task} with input '{input_data}'"
        print(f"  Result: {result}")
        
        return result
    
    def execute_data_transform(self, step: Dict[str, Any]) -> Any:
        """Execute data transformation"""
        operation = step.get('operation', '')
        input_data = self.resolve_value(step.get('input', ''))
        
        print(f"  Transform: {operation}")
        print(f"  Input: {input_data}")
        
        if operation == 'uppercase':
            result = str(input_data).upper()
        elif operation == 'lowercase':
            result = str(input_data).lower()
        elif operation == 'count':
            result = len(str(input_data))
        else:
            result = input_data
        
        print(f"  Result: {result}")
        return result
    
    def execute_condition(self, step: Dict[str, Any]) -> bool:
        """Execute conditional logic"""
        condition = step.get('condition', '')
        print(f"  Condition: {condition}")
        
        # Simple condition evaluation
        result = eval(condition, {"__builtins__": {}}, self.context)
        print(f"  Result: {result}")
        
        if result and 'then' in step:
            print("  Executing 'then' branch")
            for substep in step['then']:
                self.execute_step(substep)
        elif not result and 'else' in step:
            print("  Executing 'else' branch")
            for substep in step['else']:
                self.execute_step(substep)
        
        return result
    
    def execute_api_call(self, step: Dict[str, Any]) -> Dict[str, Any]:
        """Execute API call (simulated)"""
        url = step.get('url', '')
        method = step.get('method', 'GET')
        
        print(f"  API Call: {method} {url}")
        
        # Simulate API response
        result = {
            'status': 200,
            'data': f"Response from {url}",
            'timestamp': datetime.now().isoformat()
        }
        
        print(f"  Response: {result}")
        return result
    
    def execute_log(self, step: Dict[str, Any]) -> None:
        """Log a message"""
        message = step.get('message', '')
        # Resolve all variables in the message
        for var_name, var_value in self.context.items():
            message = message.replace(f'${var_name}', str(var_value))
        print(f"  Log: {message}")
    
    def resolve_value(self, value: Any) -> Any:
        """Resolve variable references in values"""
        if isinstance(value, str) and value.startswith('$'):
            var_name = value[1:]
            return self.context.get(var_name, value)
        return value


def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: python workflow_engine.py <workflow.yaml>")
        sys.exit(1)
    
    workflow_file = sys.argv[1]
    
    engine = WorkflowEngine()
    workflow = engine.load_workflow(workflow_file)
    results = engine.execute_workflow(workflow)
    
    print("\nFinal Results:")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
