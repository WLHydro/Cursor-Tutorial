#!/usr/bin/env python3
"""
Simple test script for AI Integration
Tests basic functionality without requiring external dependencies
"""

import json
import sys
from pathlib import Path

# Add the current directory to the path
sys.path.append(str(Path(__file__).parent))

def test_imports():
    """Test that all modules can be imported"""
    try:
        from ai_service import AIService, ProjectData, DocumentTemplate
        print("✅ AI Service imports successful")
        
        from config import config, TEMPLATE_PROMPTS
        print("✅ Config imports successful")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_ai_service_creation():
    """Test AI service creation"""
    try:
        from ai_service import AIService
        
        # Create AI service without API key (will use mock responses)
        ai_service = AIService()
        print("✅ AI Service created successfully")
        
        return ai_service
    except Exception as e:
        print(f"❌ AI Service creation failed: {e}")
        return None

def test_sample_data_loading():
    """Test loading sample project data"""
    try:
        sample_file = Path(__file__).parent.parent / "exports" / "sample-data" / "sample-project.json"
        
        if not sample_file.exists():
            print(f"❌ Sample data file not found: {sample_file}")
            return None
        
        with open(sample_file, 'r') as f:
            data = json.load(f)
        
        print(f"✅ Sample data loaded successfully")
        print(f"   Project: {data.get('project', {}).get('projectName', 'Unknown')}")
        print(f"   Risks: {len(data.get('risks', []))}")
        print(f"   Milestones: {len(data.get('milestones', []))}")
        
        return data
    except Exception as e:
        print(f"❌ Sample data loading failed: {e}")
        return None

def test_project_data_processing(ai_service, sample_data):
    """Test project data processing"""
    try:
        project_data = ai_service.process_project_data(sample_data)
        
        print("✅ Project data processing successful")
        print(f"   Project Name: {project_data.project_name}")
        print(f"   Project Type: {project_data.project_type}")
        print(f"   Budget: ${project_data.budget:,.2f}")
        print(f"   Duration: {project_data.duration_days} days")
        
        return project_data
    except Exception as e:
        print(f"❌ Project data processing failed: {e}")
        return None

def test_template_generation(ai_service, project_data):
    """Test template generation"""
    try:
        # Generate a single template type
        template = ai_service.generate_document_template("project_charter", project_data)
        
        print("✅ Template generation successful")
        print(f"   Template Name: {template.template_name}")
        print(f"   Categories: {len(template.categories)}")
        print(f"   Parameters: {len(template.parameters)}")
        print(f"   Pre-populated Content: {len(template.pre_populated_content)}")
        
        return template
    except Exception as e:
        print(f"❌ Template generation failed: {e}")
        return None

def test_configuration():
    """Test configuration loading"""
    try:
        from config import config
        
        print("✅ Configuration loaded successfully")
        print(f"   AI Model: {config.ai.model}")
        print(f"   AI Max Tokens: {config.ai.max_tokens}")
        print(f"   Document Output Format: {config.documents.output_format}")
        
        return True
    except Exception as e:
        print(f"❌ Configuration loading failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing AI Integration for Master Planning Tool")
    print("=" * 60)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed. Exiting.")
        return False
    
    # Test configuration
    if not test_configuration():
        print("\n❌ Configuration tests failed. Exiting.")
        return False
    
    # Test AI service creation
    ai_service = test_ai_service_creation()
    if not ai_service:
        print("\n❌ AI Service creation failed. Exiting.")
        return False
    
    # Test sample data loading
    sample_data = test_sample_data_loading()
    if not sample_data:
        print("\n❌ Sample data loading failed. Exiting.")
        return False
    
    # Test project data processing
    project_data = test_project_data_processing(ai_service, sample_data)
    if not project_data:
        print("\n❌ Project data processing failed. Exiting.")
        return False
    
    # Test template generation
    template = test_template_generation(ai_service, project_data)
    if not template:
        print("\n❌ Template generation failed. Exiting.")
        return False
    
    print("\n" + "=" * 60)
    print("✅ All tests passed! AI Integration is working correctly.")
    print("=" * 60)
    
    # Show sample output
    print("\n📄 Sample Generated Template:")
    print(f"Template: {template.template_name}")
    print(f"Categories: {template.categories}")
    
    if template.pre_populated_content:
        first_section = list(template.pre_populated_content.keys())[0]
        sample_content = template.pre_populated_content[first_section]
        print(f"Sample Content ({first_section}): {sample_content[:100]}...")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 