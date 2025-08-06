"""
Configuration for AI Integration in Master Planning Tool
"""

import os
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class AIConfig:
    """Configuration for AI service"""
    openai_api_key: str = ""
    model: str = "gpt-4"
    max_tokens: int = 2000
    temperature: float = 0.3
    timeout: int = 30

@dataclass
class AirtableConfig:
    """Configuration for Airtable integration"""
    api_key: str = ""
    base_id: str = ""
    table_names: Dict[str, str] = None

@dataclass
class DocumentConfig:
    """Configuration for document generation"""
    output_format: str = "json"  # json, docx, pdf
    template_language: str = "en"
    include_metadata: bool = True
    auto_save: bool = True

class Config:
    """Main configuration class for AI integration"""
    
    def __init__(self):
        self.ai = AIConfig()
        self.airtable = AirtableConfig()
        self.documents = DocumentConfig()
        
        # Load from environment variables
        self._load_from_env()
        
        # Set default table names
        if self.airtable.table_names is None:
            self.airtable.table_names = {
                "projects": "Projects",
                "risks": "Risks",
                "milestones": "Milestones", 
                "stakeholders": "Stakeholders",
                "wbs": "WBS",
                "ai_templates": "AI_Templates",
                "documents": "Documents"
            }
    
    def _load_from_env(self):
        """Load configuration from environment variables"""
        # AI Configuration
        self.ai.openai_api_key = os.getenv('OPENAI_API_KEY', '')
        self.ai.model = os.getenv('AI_MODEL', 'gpt-4')
        self.ai.max_tokens = int(os.getenv('AI_MAX_TOKENS', '2000'))
        self.ai.temperature = float(os.getenv('AI_TEMPERATURE', '0.3'))
        self.ai.timeout = int(os.getenv('AI_TIMEOUT', '30'))
        
        # Airtable Configuration
        self.airtable.api_key = os.getenv('AIRTABLE_API_KEY', '')
        self.airtable.base_id = os.getenv('AIRTABLE_BASE_ID', '')
        
        # Document Configuration
        self.documents.output_format = os.getenv('DOC_OUTPUT_FORMAT', 'json')
        self.documents.template_language = os.getenv('DOC_LANGUAGE', 'en')
        self.documents.include_metadata = os.getenv('DOC_INCLUDE_METADATA', 'true').lower() == 'true'
        self.documents.auto_save = os.getenv('DOC_AUTO_SAVE', 'true').lower() == 'true'
    
    def validate(self) -> bool:
        """Validate configuration"""
        errors = []
        
        if not self.ai.openai_api_key:
            errors.append("OpenAI API key is required")
        
        if not self.airtable.api_key:
            errors.append("Airtable API key is required")
        
        if not self.airtable.base_id:
            errors.append("Airtable base ID is required")
        
        if errors:
            print("Configuration errors:")
            for error in errors:
                print(f"  - {error}")
            return False
        
        return True
    
    def get_ai_settings(self) -> Dict[str, Any]:
        """Get AI service settings"""
        return {
            "api_key": self.ai.openai_api_key,
            "model": self.ai.model,
            "max_tokens": self.ai.max_tokens,
            "temperature": self.ai.temperature,
            "timeout": self.ai.timeout
        }
    
    def get_airtable_settings(self) -> Dict[str, Any]:
        """Get Airtable settings"""
        return {
            "api_key": self.airtable.api_key,
            "base_id": self.airtable.base_id,
            "table_names": self.airtable.table_names
        }
    
    def get_document_settings(self) -> Dict[str, Any]:
        """Get document generation settings"""
        return {
            "output_format": self.documents.output_format,
            "template_language": self.documents.template_language,
            "include_metadata": self.documents.include_metadata,
            "auto_save": self.documents.auto_save
        }

# Global configuration instance
config = Config()

# Template prompts configuration
TEMPLATE_PROMPTS = {
    "project_charter": {
        "system_prompt": "You are an expert project management consultant specializing in project charter development.",
        "user_prompt_template": """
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
        """
    },
    
    "risk_register": {
        "system_prompt": "You are an expert risk management consultant specializing in project risk assessment and mitigation.",
        "user_prompt_template": """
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
        """
    },
    
    "work_breakdown_structure": {
        "system_prompt": "You are an expert project planner specializing in Work Breakdown Structure (WBS) development.",
        "user_prompt_template": """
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
        """
    },
    
    "schedule_management": {
        "system_prompt": "You are an expert project scheduler specializing in project timeline and schedule management.",
        "user_prompt_template": """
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
}

# Document template configurations
DOCUMENT_TEMPLATES = {
    "project_charter": {
        "sections": [
            "Executive Summary",
            "Project Overview", 
            "Scope Statement",
            "Stakeholder Analysis",
            "Risk Assessment",
            "Success Criteria",
            "Project Organization",
            "Approval"
        ],
        "required_fields": [
            "project_name",
            "project_manager", 
            "start_date",
            "end_date",
            "budget",
            "objectives"
        ]
    },
    
    "risk_register": {
        "sections": [
            "Risk Summary",
            "Risk Categories",
            "Risk Assessment Matrix",
            "Risk Details",
            "Mitigation Strategies",
            "Risk Monitoring"
        ],
        "required_fields": [
            "risk_id",
            "risk_description",
            "probability",
            "impact",
            "risk_score"
        ]
    },
    
    "work_breakdown_structure": {
        "sections": [
            "WBS Overview",
            "WBS Structure",
            "Work Packages",
            "Cost Accounts",
            "Resource Requirements",
            "Deliverables"
        ],
        "required_fields": [
            "wbs_code",
            "description",
            "level",
            "responsible_party"
        ]
    }
}

# Export configurations
EXPORT_CONFIGS = {
    "json": {
        "indent": 2,
        "ensure_ascii": False,
        "default": str
    },
    "csv": {
        "encoding": "utf-8",
        "delimiter": ",",
        "quotechar": '"'
    },
    "excel": {
        "engine": "openpyxl",
        "sheet_name": "Project Data"
    }
} 