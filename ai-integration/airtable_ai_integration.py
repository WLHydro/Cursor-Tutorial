"""
Airtable AI Integration for Master Planning Tool
Connects AI service with Airtable for automated document generation
"""

import json
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime
import requests
from ai_service import AIService, ProjectData, DocumentTemplate

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AirtableAIIntegration:
    """Integration between Airtable and AI service for document generation"""
    
    def __init__(self, airtable_api_key: str, base_id: str, ai_service: AIService):
        """
        Initialize Airtable AI integration
        
        Args:
            airtable_api_key: Airtable API key
            base_id: Airtable base ID
            ai_service: Initialized AI service instance
        """
        self.api_key = airtable_api_key
        self.base_id = base_id
        self.ai_service = ai_service
        self.base_url = f"https://api.airtable.com/v0/{base_id}"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        # Table names mapping
        self.tables = {
            "projects": "Projects",
            "risks": "Risks", 
            "milestones": "Milestones",
            "stakeholders": "Stakeholders",
            "wbs": "WBS",
            "ai_templates": "AI_Templates"
        }
    
    def fetch_project_data(self, project_id: str) -> Dict[str, Any]:
        """
        Fetch complete project data from Airtable
        
        Args:
            project_id: Airtable record ID of the project
            
        Returns:
            Complete project data dictionary
        """
        try:
            project_data = {
                "project": {},
                "risks": [],
                "milestones": [],
                "stakeholders": [],
                "wbs": []
            }
            
            # Fetch project details
            project_response = requests.get(
                f"{self.base_url}/{self.tables['projects']}/{project_id}",
                headers=self.headers
            )
            project_response.raise_for_status()
            project_data["project"] = project_response.json()["fields"]
            
            # Fetch related risks
            risks_response = requests.get(
                f"{self.base_url}/{self.tables['risks']}",
                headers=self.headers,
                params={"filterByFormula": f"{{Project}} = '{project_id}'"}
            )
            risks_response.raise_for_status()
            project_data["risks"] = [record["fields"] for record in risks_response.json()["records"]]
            
            # Fetch related milestones
            milestones_response = requests.get(
                f"{self.base_url}/{self.tables['milestones']}",
                headers=self.headers,
                params={"filterByFormula": f"{{Project}} = '{project_id}'"}
            )
            milestones_response.raise_for_status()
            project_data["milestones"] = [record["fields"] for record in milestones_response.json()["records"]]
            
            # Fetch related stakeholders
            stakeholders_response = requests.get(
                f"{self.base_url}/{self.tables['stakeholders']}",
                headers=self.headers,
                params={"filterByFormula": f"{{Project}} = '{project_id}'"}
            )
            stakeholders_response.raise_for_status()
            project_data["stakeholders"] = [record["fields"] for record in stakeholders_response.json()["records"]]
            
            # Fetch related WBS items
            wbs_response = requests.get(
                f"{self.base_url}/{self.tables['wbs']}",
                headers=self.headers,
                params={"filterByFormula": f"{{Project}} = '{project_id}'"}
            )
            wbs_response.raise_for_status()
            project_data["wbs"] = [record["fields"] for record in wbs_response.json()["records"]]
            
            logger.info(f"Successfully fetched project data for project ID: {project_id}")
            return project_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching project data: {e}")
            raise
    
    def generate_ai_templates_for_project(self, project_id: str) -> Dict[str, DocumentTemplate]:
        """
        Generate AI-powered templates for a specific project
        
        Args:
            project_id: Airtable record ID of the project
            
        Returns:
            Dictionary of generated document templates
        """
        try:
            # Fetch project data from Airtable
            project_data = self.fetch_project_data(project_id)
            
            # Process data through AI service
            structured_data = self.ai_service.process_project_data(project_data)
            
            # Generate all templates
            templates = self.ai_service.generate_all_templates(structured_data)
            
            logger.info(f"Generated {len(templates)} AI templates for project ID: {project_id}")
            return templates
            
        except Exception as e:
            logger.error(f"Error generating AI templates: {e}")
            raise
    
    def save_ai_templates_to_airtable(self, project_id: str, templates: Dict[str, DocumentTemplate]):
        """
        Save generated AI templates back to Airtable
        
        Args:
            project_id: Airtable record ID of the project
            templates: Dictionary of generated document templates
        """
        try:
            # Check if AI_Templates table exists, create if not
            self._ensure_ai_templates_table()
            
            # Prepare template records for Airtable
            template_records = []
            
            for template_name, template in templates.items():
                record = {
                    "fields": {
                        "Project": [project_id],
                        "Template_Name": template_name,
                        "Categories": template.categories,
                        "Parameters": json.dumps(template.parameters),
                        "Pre_Populated_Content": json.dumps(template.pre_populated_content),
                        "Generated_Date": datetime.now().isoformat(),
                        "Status": "Generated"
                    }
                }
                template_records.append(record)
            
            # Save templates to Airtable
            response = requests.post(
                f"{self.base_url}/{self.tables['ai_templates']}",
                headers=self.headers,
                json={"records": template_records}
            )
            response.raise_for_status()
            
            logger.info(f"Saved {len(template_records)} AI templates to Airtable for project ID: {project_id}")
            
        except Exception as e:
            logger.error(f"Error saving AI templates to Airtable: {e}")
            raise
    
    def _ensure_ai_templates_table(self):
        """Ensure AI_Templates table exists in Airtable base"""
        try:
            # Try to fetch the AI_Templates table
            response = requests.get(
                f"{self.base_url}/{self.tables['ai_templates']}",
                headers=self.headers,
                params={"maxRecords": 1}
            )
            
            if response.status_code == 404:
                logger.warning("AI_Templates table not found. Please create it manually in Airtable with the following fields:")
                logger.warning("- Project (Link to Projects)")
                logger.warning("- Template_Name (Single line text)")
                logger.warning("- Categories (Long text)")
                logger.warning("- Parameters (Long text)")
                logger.warning("- Pre_Populated_Content (Long text)")
                logger.warning("- Generated_Date (Date)")
                logger.warning("- Status (Single select: Generated, Applied, Archived)")
                
        except Exception as e:
            logger.error(f"Error checking AI_Templates table: {e}")
    
    def apply_template_to_document(self, template_id: str, document_type: str) -> Dict[str, Any]:
        """
        Apply AI-generated template to create a document
        
        Args:
            template_id: Airtable record ID of the AI template
            document_type: Type of document to create
            
        Returns:
            Document data with applied template
        """
        try:
            # Fetch template from Airtable
            response = requests.get(
                f"{self.base_url}/{self.tables['ai_templates']}/{template_id}",
                headers=self.headers
            )
            response.raise_for_status()
            
            template_data = response.json()["fields"]
            
            # Create document with applied template
            document = {
                "document_type": document_type,
                "template_applied": template_data["Template_Name"],
                "sections": {},
                "metadata": {
                    "generated_date": datetime.now().isoformat(),
                    "template_id": template_id
                }
            }
            
            # Apply pre-populated content
            pre_populated = json.loads(template_data.get("Pre_Populated_Content", "{}"))
            document["sections"] = pre_populated
            
            # Apply parameters
            parameters = json.loads(template_data.get("Parameters", "{}"))
            document["parameters"] = parameters
            
            logger.info(f"Applied template {template_data['Template_Name']} to {document_type} document")
            return document
            
        except Exception as e:
            logger.error(f"Error applying template to document: {e}")
            raise
    
    def get_project_ai_summary(self, project_id: str) -> Dict[str, Any]:
        """
        Get AI-generated summary for a project
        
        Args:
            project_id: Airtable record ID of the project
            
        Returns:
            AI summary of the project
        """
        try:
            # Fetch project data
            project_data = self.fetch_project_data(project_id)
            structured_data = self.ai_service.process_project_data(project_data)
            
            # Generate summary using AI
            summary_prompt = f"""
            Provide a comprehensive project summary for:
            
            Project: {structured_data.project_name}
            Type: {structured_data.project_type}
            Budget: ${structured_data.budget:,.2f}
            Duration: {structured_data.duration_days} days
            Objectives: {structured_data.objectives}
            
            Number of Risks: {len(structured_data.risks)}
            Number of Milestones: {len(structured_data.milestones)}
            Number of Stakeholders: {len(structured_data.stakeholders)}
            
            Generate a summary including:
            1. Project overview and key highlights
            2. Risk assessment summary
            3. Key milestones and timeline
            4. Stakeholder analysis
            5. Recommendations for project success
            
            Return as JSON with structure:
            {{
                "project_overview": "overview text",
                "risk_summary": "risk assessment summary",
                "timeline_summary": "milestone and timeline summary", 
                "stakeholder_summary": "stakeholder analysis summary",
                "recommendations": ["recommendation1", "recommendation2", ...],
                "key_metrics": {{
                    "total_risks": 0,
                    "high_risk_count": 0,
                    "milestone_count": 0,
                    "stakeholder_count": 0
                }}
            }}
            """
            
            response = self.ai_service._call_ai_model(summary_prompt)
            summary = json.loads(response)
            
            # Add metadata
            summary["metadata"] = {
                "project_id": project_id,
                "generated_date": datetime.now().isoformat(),
                "ai_model": self.ai_service.model
            }
            
            return summary
            
        except Exception as e:
            logger.error(f"Error generating project AI summary: {e}")
            raise
    
    def batch_process_projects(self, project_ids: List[str]) -> Dict[str, Any]:
        """
        Process multiple projects in batch
        
        Args:
            project_ids: List of Airtable project record IDs
            
        Returns:
            Batch processing results
        """
        results = {
            "processed": [],
            "failed": [],
            "summary": {}
        }
        
        for project_id in project_ids:
            try:
                # Generate templates
                templates = self.generate_ai_templates_for_project(project_id)
                
                # Save to Airtable
                self.save_ai_templates_to_airtable(project_id, templates)
                
                # Generate summary
                summary = self.get_project_ai_summary(project_id)
                
                results["processed"].append({
                    "project_id": project_id,
                    "templates_generated": len(templates),
                    "summary": summary
                })
                
                logger.info(f"Successfully processed project ID: {project_id}")
                
            except Exception as e:
                logger.error(f"Failed to process project ID {project_id}: {e}")
                results["failed"].append({
                    "project_id": project_id,
                    "error": str(e)
                })
        
        # Generate batch summary
        results["summary"] = {
            "total_projects": len(project_ids),
            "successful": len(results["processed"]),
            "failed": len(results["failed"]),
            "success_rate": len(results["processed"]) / len(project_ids) * 100
        }
        
        return results

# Example usage
if __name__ == "__main__":
    # Configuration
    AIRTABLE_API_KEY = "your_airtable_api_key"
    AIRTABLE_BASE_ID = "your_base_id"
    OPENAI_API_KEY = "your_openai_api_key"
    
    # Initialize services
    ai_service = AIService(api_key=OPENAI_API_KEY)
    airtable_ai = AirtableAIIntegration(AIRTABLE_API_KEY, AIRTABLE_BASE_ID, ai_service)
    
    # Example: Process a single project
    project_id = "rec1234567890"
    
    try:
        # Generate AI templates
        templates = airtable_ai.generate_ai_templates_for_project(project_id)
        
        # Save to Airtable
        airtable_ai.save_ai_templates_to_airtable(project_id, templates)
        
        # Get AI summary
        summary = airtable_ai.get_project_ai_summary(project_id)
        
        print(f"Successfully processed project {project_id}")
        print(f"Generated {len(templates)} templates")
        print(f"Summary: {summary['project_overview'][:100]}...")
        
    except Exception as e:
        print(f"Error processing project: {e}") 