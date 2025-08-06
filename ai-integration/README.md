# AI Integration for Master Planning Tool

This module provides AI-powered document generation and pre-population capabilities for the Master Planning Tool. It uses OpenAI's GPT models to analyze project data and automatically generate appropriate categories, parameters, and pre-populated content for project documentation.

## Features

- 🤖 **AI-Powered Document Generation**: Automatically generates document templates with appropriate categories and parameters
- 📊 **Project Data Analysis**: Analyzes project information to create tailored documentation
- 🔄 **Airtable Integration**: Seamlessly integrates with Airtable for data retrieval and storage
- 📝 **Template Pre-population**: Generates suggested content for document sections
- 📈 **Project Summaries**: Creates comprehensive AI-generated project summaries
- 🎯 **Risk Assessment**: Provides intelligent risk categorization and mitigation strategies
- 📋 **Work Breakdown Structure**: Generates WBS frameworks based on project scope

## Quick Start

### 1. Installation

```bash
# Navigate to the ai-integration directory
cd ai-integration

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

Set up environment variables:

```bash
# AI Configuration
export OPENAI_API_KEY="your_openai_api_key"
export AI_MODEL="gpt-4"
export AI_MAX_TOKENS="2000"
export AI_TEMPERATURE="0.3"

# Airtable Configuration (optional)
export AIRTABLE_API_KEY="your_airtable_api_key"
export AIRTABLE_BASE_ID="your_base_id"

# Document Configuration
export DOC_OUTPUT_FORMAT="json"
export DOC_LANGUAGE="en"
```

### 3. Run Demo

```bash
# Run complete demo
python main.py --demo

# Generate AI templates only
python main.py --templates

# Generate project summary only
python main.py --summary

# Show configuration
python main.py --config
```

## Architecture

### Core Components

1. **AIService** (`ai_service.py`)
   - Handles AI model interactions
   - Processes project data
   - Generates document templates
   - Provides mock responses for testing

2. **AirtableAIIntegration** (`airtable_ai_integration.py`)
   - Connects AI service with Airtable
   - Fetches project data from Airtable
   - Saves generated templates back to Airtable
   - Provides batch processing capabilities

3. **Configuration** (`config.py`)
   - Manages all configuration settings
   - Loads from environment variables
   - Provides validation
   - Contains template prompts and document structures

### Data Flow

```
Project Data (Airtable/JSON) 
    ↓
AIService.process_project_data()
    ↓
Structured ProjectData
    ↓
AI Model Analysis
    ↓
DocumentTemplate Generation
    ↓
Export to JSON/Airtable
```

## Usage Examples

### Basic AI Template Generation

```python
from ai_service import AIService
import json

# Initialize AI service
ai_service = AIService(api_key="your_openai_api_key")

# Load project data
with open("sample-project.json", 'r') as f:
    project_data = json.load(f)

# Process project data
structured_data = ai_service.process_project_data(project_data)

# Generate all templates
templates = ai_service.generate_all_templates(structured_data)

# Export templates
ai_service.export_templates_to_json(templates, "generated-templates.json")
```

### Airtable Integration

```python
from airtable_ai_integration import AirtableAIIntegration
from ai_service import AIService

# Initialize services
ai_service = AIService(api_key="your_openai_api_key")
airtable_ai = AirtableAIIntegration(
    airtable_api_key="your_airtable_api_key",
    base_id="your_base_id",
    ai_service=ai_service
)

# Generate templates for a project
project_id = "rec1234567890"
templates = airtable_ai.generate_ai_templates_for_project(project_id)

# Save to Airtable
airtable_ai.save_ai_templates_to_airtable(project_id, templates)

# Get AI summary
summary = airtable_ai.get_project_ai_summary(project_id)
```

### Custom Template Generation

```python
# Generate specific template type
template = ai_service.generate_document_template("project_charter", project_data)

print(f"Categories: {template.categories}")
print(f"Parameters: {template.parameters}")
print(f"Pre-populated content: {template.pre_populated_content}")
```

## Document Types Supported

### 1. Project Charter
- Executive Summary
- Project Overview
- Scope Statement
- Stakeholder Analysis
- Risk Assessment
- Success Criteria

### 2. Risk Register
- Risk Categories and Subcategories
- Assessment Criteria
- Mitigation Strategies
- Risk Matrix
- Additional Risk Identification

### 3. Work Breakdown Structure (WBS)
- WBS Levels and Structure
- Work Package Categories
- Cost Account Structure
- Resource Requirements
- Schedule Integration

### 4. Schedule Management
- Schedule Phases and Activities
- Critical Path Analysis
- Resource Allocation
- Schedule Monitoring
- WBS Integration

## Configuration Options

### AI Settings
- `AI_MODEL`: OpenAI model to use (default: "gpt-4")
- `AI_MAX_TOKENS`: Maximum tokens for responses (default: 2000)
- `AI_TEMPERATURE`: Response creativity (default: 0.3)
- `AI_TIMEOUT`: Request timeout in seconds (default: 30)

### Airtable Settings
- `AIRTABLE_API_KEY`: Your Airtable API key
- `AIRTABLE_BASE_ID`: Your Airtable base ID
- Table names can be customized in `config.py`

### Document Settings
- `DOC_OUTPUT_FORMAT`: Output format (json, docx, pdf)
- `DOC_LANGUAGE`: Template language (default: "en")
- `DOC_INCLUDE_METADATA`: Include metadata in exports
- `DOC_AUTO_SAVE`: Auto-save generated documents

## Airtable Setup

### Required Tables

1. **Projects** - Main project information
2. **Risks** - Risk register data
3. **Milestones** - Project milestones
4. **Stakeholders** - Stakeholder information
5. **WBS** - Work breakdown structure
6. **AI_Templates** - Generated AI templates (auto-created)

### AI_Templates Table Structure

Create this table in your Airtable base:

| Field Name | Type | Description |
|------------|------|-------------|
| Project | Link to Projects | Associated project |
| Template_Name | Single line text | Template type (e.g., "project_charter") |
| Categories | Long text | JSON array of categories |
| Parameters | Long text | JSON object of parameters |
| Pre_Populated_Content | Long text | JSON object of pre-populated content |
| Generated_Date | Date | When template was generated |
| Status | Single select | Generated, Applied, Archived |

## Testing

### Run Tests Without API Keys

The system includes mock responses for testing without OpenAI API keys:

```bash
# This will work without API keys (uses mock responses)
python main.py --templates
```

### Validate Configuration

```bash
python main.py --validate
```

### Test with Sample Data

```bash
# Uses the sample project data in exports/sample-data/
python main.py --demo
```

## Output Examples

### Generated Template Structure

```json
{
  "project_charter": {
    "template_name": "project_charter",
    "categories": [
      "Executive Summary",
      "Project Overview",
      "Scope Statement",
      "Stakeholder Analysis",
      "Risk Assessment"
    ],
    "parameters": {
      "Executive Summary": {
        "project_name": "Office Building Renovation",
        "budget": "$2,500,000",
        "duration": "7.5 months"
      }
    },
    "pre_populated_content": {
      "executive_summary": "This project involves the comprehensive renovation...",
      "project_overview": "The renovation project aims to modernize...",
      "scope_statement": "The project scope includes all interior renovation work..."
    }
  }
}
```

### Project Summary Structure

```json
{
  "project_overview": "Comprehensive renovation of 3-story office building...",
  "risk_summary": "Project faces moderate risk profile with 3 identified risks...",
  "timeline_summary": "7.5-month project with 4 key milestones...",
  "stakeholder_summary": "Multiple stakeholders identified with varying influence levels...",
  "recommendations": [
    "Implement early risk mitigation strategies",
    "Establish clear communication protocols",
    "Monitor budget closely for material cost escalation"
  ],
  "key_metrics": {
    "total_risks": 3,
    "high_risk_count": 1,
    "milestone_count": 4,
    "stakeholder_count": 8
  }
}
```

## Troubleshooting

### Common Issues

1. **No OpenAI API Key**
   - Set `OPENAI_API_KEY` environment variable
   - Or use mock responses for testing

2. **Airtable Connection Issues**
   - Verify `AIRTABLE_API_KEY` and `AIRTABLE_BASE_ID`
   - Check table names match configuration
   - Ensure proper permissions

3. **Template Generation Fails**
   - Check project data structure
   - Verify JSON format is valid
   - Review AI model response format

4. **Import Errors**
   - Install all requirements: `pip install -r requirements.txt`
   - Check Python version (3.8+ required)
   - Verify file paths are correct

### Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

1. Follow the existing code structure
2. Add tests for new features
3. Update documentation
4. Use type hints
5. Follow PEP 8 style guidelines

## License

This module is part of the Master Planning Tool project.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the configuration
3. Test with sample data first
4. Check logs for detailed error messages 