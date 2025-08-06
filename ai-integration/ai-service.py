"""
AI Service for Master Planning Tool
Handles AI-powered document pre-population and categorization
"""

import json
import logging
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import openai
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ProjectData:
    """Structured project data for AI processing"""
    project_name: str
    project_type: str
    budget: float
    duration_days: int
    objectives: str
    scope: str
    risks: List[Dict]
    milestones: List[Dict]
    stakeholders: List[Dict]

@dataclass
class DocumentTemplate:
    """Document template with AI-generated parameters"""
    template_name: str
    categories: List[str]
    parameters: Dict[str, Any]
    pre_populated_content: Dict[str, str]

class AIService:
    """AI service for document pre-population and categorization"""
    
    def __init__(self, api_key: str = None, model: str = "gpt-4"):
        """
        Initialize AI service
        
        Args:
            api_key: OpenAI API key (can be set via environment variable)
            model: AI model to use for processing
        """
        self.model = model
        if api_key:
            openai.api_key = api_key
        else:
            # Try to get from environment variable
            import os
            api_key = os.getenv('OPENAI_API_KEY')
            if api_key:
                openai.api_key = api_key
            else:
                logger.warning("No OpenAI API key provided. Some features may not work.")
        
        self.template_prompts = self._load_template_prompts()
    
    def _load_template_prompts(self) -> Dict[str, str]:
        """Load template-specific prompts for AI processing"""
        return {
            "project_charter": """
            Analyze the following project data and generate appropriate categories and parameters for a Project Charter document:
            
            Project Information:
            - Name: {project_name}
            - Type: {project_type}
            - Budget: ${budget:,.2f}
            - Duration: {duration_days} days
            - Objectives: {objectives}
            - Scope: {scope}
            
            Generate the following:
            1. Document categories (e.g., Executive Summary, Project Overview, Scope Statement, etc.)
            2. Key parameters for each category
            3. Pre-populated content suggestions
            4. Risk assessment categories
            5. Stakeholder analysis framework
            
            Return as JSON with structure:
            {{
                "categories": ["category1", "category2", ...],
                "parameters": {{
                    "category1": {{"param1": "value1", ...}},
                    ...
                }},
                "pre_populated_content": {{
                    "section1": "suggested content",
                    ...
                }},
                "risk_categories": ["category1", "category2", ...],
                "stakeholder_framework": {{
                    "analysis_criteria": ["criteria1", ...],
                    "engagement_levels": ["level1", ...]
                }}
            }}
            """,
            
            "risk_register": """
            Analyze the project risks and generate a comprehensive risk register structure:
            
            Project: {project_name}
            Project Type: {project_type}
            Budget: ${budget:,.2f}
            
            Existing Risks: {risks}
            
            Generate:
            1. Risk categories and subcategories
            2. Risk assessment criteria
            3. Mitigation strategy templates
            4. Risk monitoring parameters
            5. Additional risks to consider based on project type
            
            Return as JSON with structure:
            {{
                "risk_categories": {{
                    "primary": ["category1", ...],
                    "subcategories": {{
                        "category1": ["sub1", "sub2", ...]
                    }}
                }},
                "assessment_criteria": {{
                    "probability_levels": ["Very Low", "Low", "Medium", "High", "Very High"],
                    "impact_levels": ["Very Low", "Low", "Medium", "High", "Very High"],
                    "risk_matrix": {{
                        "Very Low": {{"Very Low": "Green", "Low": "Green", ...}},
                        ...
                    }}
                }},
                "mitigation_strategies": {{
                    "avoid": "strategies for risk avoidance",
                    "transfer": "strategies for risk transfer",
                    "mitigate": "strategies for risk mitigation",
                    "accept": "criteria for risk acceptance"
                }},
                "additional_risks": [
                    {{"category": "category", "description": "description", "probability": "level", "impact": "level"}}
                ]
            }}
            """,
            
            "work_breakdown_structure": """
            Generate a Work Breakdown Structure (WBS) framework for the project:
            
            Project: {project_name}
            Type: {project_type}
            Scope: {scope}
            Budget: ${budget:,.2f}
            Duration: {duration_days} days
            
            Generate:
            1. WBS levels and structure
            2. Work package categories
            3. Cost account structure
            4. Resource requirements framework
            5. Schedule integration points
            
            Return as JSON with structure:
            {{
                "wbs_levels": {{
                    "level_1": "Project",
                    "level_2": ["Phase1", "Phase2", ...],
                    "level_3": {{
                        "Phase1": ["WorkPackage1", "WorkPackage2", ...],
                        ...
                    }},
                    "level_4": {{
                        "WorkPackage1": ["Activity1", "Activity2", ...],
                        ...
                    }}
                }},
                "work_packages": [
                    {{
                        "code": "WP001",
                        "name": "Work Package Name",
                        "description": "Description",
                        "deliverables": ["deliverable1", ...],
                        "estimated_hours": 0,
                        "estimated_cost": 0,
                        "dependencies": ["dependency1", ...]
                    }}
                ],
                "cost_accounts": {{
                    "structure": ["account1", "account2", ...],
                    "categories": ["Labor", "Materials", "Equipment", "Overhead", "Contingency"]
                }},
                "resource_framework": {{
                    "resource_types": ["type1", "type2", ...],
                    "skill_requirements": ["skill1", "skill2", ...],
                    "availability_assumptions": "assumptions"
                }}
            }}
            """,
            
            "schedule_management": """
            Generate a schedule management framework for the project:
            
            Project: {project_name}
            Duration: {duration_days} days
            Milestones: {milestones}
            
            Generate:
            1. Schedule phases and activities
            2. Critical path analysis framework
            3. Resource allocation structure
            4. Schedule monitoring parameters
            5. Integration with WBS
            
            Return as JSON with structure:
            {{
                "schedule_phases": [
                    {{
                        "phase_name": "Phase Name",
                        "duration_days": 0,
                        "activities": [
                            {{
                                "activity_name": "Activity Name",
                                "duration_days": 0,
                                "predecessors": ["activity1", ...],
                                "successors": ["activity2", ...],
                                "resource_requirements": ["resource1", ...],
                                "deliverables": ["deliverable1", ...]
                            }}
                        ]
                    }}
                ],
                "critical_path_framework": {{
                    "identification_criteria": ["criteria1", ...],
                    "monitoring_parameters": ["parameter1", ...],
                    "float_analysis": "analysis approach"
                }},
                "resource_allocation": {{
                    "allocation_methods": ["method1", "method2", ...],
                    "leveling_techniques": ["technique1", "technique2", ...],
                    "constraints": ["constraint1", "constraint2", ...]
                }},
                "schedule_monitoring": {{
                    "progress_tracking": ["metric1", "metric2", ...],
                    "variance_analysis": ["variance1", "variance2", ...],
                    "forecasting_methods": ["method1", "method2", ...]
                }}
            }}
            """
        }
    
    def process_project_data(self, project_data: Dict[str, Any]) -> ProjectData:
        """
        Process raw project data into structured format
        
        Args:
            project_data: Raw project data from Airtable or other sources
            
        Returns:
            Structured ProjectData object
        """
        try:
            # Extract project information
            project = project_data.get('project', {})
            
            # Calculate duration
            from datetime import datetime
            start_date = datetime.strptime(project.get('startDate', ''), '%Y-%m-%d')
            end_date = datetime.strptime(project.get('endDate', ''), '%Y-%m-%d')
            duration_days = (end_date - start_date).days
            
            return ProjectData(
                project_name=project.get('projectName', ''),
                project_type=project.get('projectType', ''),
                budget=float(project.get('budget', 0)),
                duration_days=duration_days,
                objectives=project.get('objectives', ''),
                scope=project.get('scope', ''),
                risks=project_data.get('risks', []),
                milestones=project_data.get('milestones', []),
                stakeholders=project_data.get('stakeholders', [])
            )
        except Exception as e:
            logger.error(f"Error processing project data: {e}")
            raise
    
    def generate_document_template(self, template_type: str, project_data: ProjectData) -> DocumentTemplate:
        """
        Generate document template with AI-powered pre-population
        
        Args:
            template_type: Type of document template (project_charter, risk_register, etc.)
            project_data: Structured project data
            
        Returns:
            DocumentTemplate with AI-generated categories and parameters
        """
        try:
            if template_type not in self.template_prompts:
                raise ValueError(f"Unknown template type: {template_type}")
            
            # Prepare prompt with project data
            prompt = self.template_prompts[template_type].format(
                project_name=project_data.project_name,
                project_type=project_data.project_type,
                budget=project_data.budget,
                duration_days=project_data.duration_days,
                objectives=project_data.objectives,
                scope=project_data.scope,
                risks=json.dumps(project_data.risks, indent=2),
                milestones=json.dumps(project_data.milestones, indent=2)
            )
            
            # Call AI model
            response = self._call_ai_model(prompt)
            
            # Parse response
            ai_result = json.loads(response)
            
            return DocumentTemplate(
                template_name=template_type,
                categories=ai_result.get('categories', []),
                parameters=ai_result.get('parameters', {}),
                pre_populated_content=ai_result.get('pre_populated_content', {})
            )
            
        except Exception as e:
            logger.error(f"Error generating document template: {e}")
            raise
    
    def _call_ai_model(self, prompt: str) -> str:
        """
        Call AI model with prompt
        
        Args:
            prompt: Prompt to send to AI model
            
        Returns:
            AI model response
        """
        try:
            if not openai.api_key:
                # Return mock response for testing
                return self._get_mock_response(prompt)
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert project management consultant specializing in document generation and project planning."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000,
                temperature=0.3
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Error calling AI model: {e}")
            # Return mock response as fallback
            return self._get_mock_response(prompt)
    
    def _get_mock_response(self, prompt: str) -> str:
        """Generate mock response for testing without API key"""
        if "project_charter" in prompt:
            return json.dumps({
                "categories": ["Executive Summary", "Project Overview", "Scope Statement", "Stakeholder Analysis", "Risk Assessment"],
                "parameters": {
                    "Executive Summary": {"project_name": "Office Building Renovation", "budget": "$2,500,000", "duration": "7.5 months"},
                    "Project Overview": {"objectives": "Complete renovation to modern standards", "success_criteria": "On time, within budget, 30% energy efficiency"},
                    "Scope Statement": {"in_scope": "Interior renovation, HVAC, electrical, plumbing", "out_of_scope": "Structural changes, exterior facade major changes"}
                },
                "pre_populated_content": {
                    "executive_summary": "This project involves the comprehensive renovation of a 3-story office building...",
                    "project_overview": "The renovation project aims to modernize the existing office space...",
                    "scope_statement": "The project scope includes all interior renovation work..."
                },
                "risk_categories": ["Technical", "Schedule", "Cost", "Resource", "External"],
                "stakeholder_framework": {
                    "analysis_criteria": ["Influence", "Interest", "Impact"],
                    "engagement_levels": ["Inform", "Consult", "Involve", "Collaborate", "Empower"]
                }
            })
        elif "risk_register" in prompt:
            return json.dumps({
                "risk_categories": {
                    "primary": ["Technical", "Schedule", "Cost", "Resource", "External"],
                    "subcategories": {
                        "Technical": ["Design", "Technology", "Quality", "Performance"],
                        "Schedule": ["Delays", "Dependencies", "Resource Availability"],
                        "Cost": ["Budget Overruns", "Material Escalation", "Scope Creep"]
                    }
                },
                "assessment_criteria": {
                    "probability_levels": ["Very Low", "Low", "Medium", "High", "Very High"],
                    "impact_levels": ["Very Low", "Low", "Medium", "High", "Very High"],
                    "risk_matrix": {
                        "Very Low": {"Very Low": "Green", "Low": "Green", "Medium": "Yellow", "High": "Orange", "Very High": "Red"},
                        "Low": {"Very Low": "Green", "Low": "Yellow", "Medium": "Yellow", "High": "Orange", "Very High": "Red"},
                        "Medium": {"Very Low": "Yellow", "Low": "Yellow", "Medium": "Orange", "High": "Orange", "Very High": "Red"},
                        "High": {"Very Low": "Orange", "Low": "Orange", "Medium": "Orange", "High": "Red", "Very High": "Red"},
                        "Very High": {"Very Low": "Red", "Low": "Red", "Medium": "Red", "High": "Red", "Very High": "Red"}
                    }
                },
                "mitigation_strategies": {
                    "avoid": "Eliminate risk by changing project approach",
                    "transfer": "Transfer risk to third party (insurance, contracts)",
                    "mitigate": "Reduce probability or impact of risk",
                    "accept": "Accept risk and prepare contingency plans"
                },
                "additional_risks": [
                    {"category": "Technical", "description": "Design changes during construction", "probability": "Medium", "impact": "High"},
                    {"category": "Schedule", "description": "Weather delays affecting exterior work", "probability": "Medium", "impact": "Medium"}
                ]
            })
        else:
            return json.dumps({"categories": [], "parameters": {}, "pre_populated_content": {}})
    
    def generate_all_templates(self, project_data: ProjectData) -> Dict[str, DocumentTemplate]:
        """
        Generate all document templates for a project
        
        Args:
            project_data: Structured project data
            
        Returns:
            Dictionary of document templates
        """
        templates = {}
        
        for template_type in self.template_prompts.keys():
            try:
                templates[template_type] = self.generate_document_template(template_type, project_data)
                logger.info(f"Generated template: {template_type}")
            except Exception as e:
                logger.error(f"Failed to generate template {template_type}: {e}")
        
        return templates
    
    def export_templates_to_json(self, templates: Dict[str, DocumentTemplate], output_path: str):
        """
        Export generated templates to JSON file
        
        Args:
            templates: Dictionary of document templates
            output_path: Path to save JSON file
        """
        try:
            export_data = {}
            
            for template_name, template in templates.items():
                export_data[template_name] = {
                    "template_name": template.template_name,
                    "categories": template.categories,
                    "parameters": template.parameters,
                    "pre_populated_content": template.pre_populated_content
                }
            
            with open(output_path, 'w') as f:
                json.dump(export_data, f, indent=2)
            
            logger.info(f"Templates exported to: {output_path}")
            
        except Exception as e:
            logger.error(f"Error exporting templates: {e}")
            raise

# Example usage
if __name__ == "__main__":
    # Load sample project data
    with open("exports/sample-data/sample-project.json", 'r') as f:
        sample_data = json.load(f)
    
    # Initialize AI service
    ai_service = AIService()
    
    # Process project data
    project_data = ai_service.process_project_data(sample_data)
    
    # Generate all templates
    templates = ai_service.generate_all_templates(project_data)
    
    # Export templates
    ai_service.export_templates_to_json(templates, "exports/ai-generated-templates.json")
    
    print("AI template generation completed!") 