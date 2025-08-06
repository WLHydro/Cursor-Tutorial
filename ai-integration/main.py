#!/usr/bin/env python3
"""
Main script for AI Integration in Master Planning Tool
Demonstrates AI-powered document generation and provides CLI interface
"""

import json
import argparse
import logging
import sys
from pathlib import Path
from typing import Dict, Any

# Add the ai-integration directory to the path
sys.path.append(str(Path(__file__).parent))

from ai_service import AIService, ProjectData
from airtable_ai_integration import AirtableAIIntegration
from config import config, TEMPLATE_PROMPTS

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class AIIntegrationDemo:
    """Demo class for AI integration functionality"""
    
    def __init__(self):
        self.ai_service = None
        self.airtable_ai = None
        self.sample_data = None
    
    def initialize_services(self):
        """Initialize AI and Airtable services"""
        try:
            # Initialize AI service
            ai_settings = config.get_ai_settings()
            self.ai_service = AIService(
                api_key=ai_settings["api_key"],
                model=ai_settings["model"]
            )
            logger.info("AI service initialized successfully")
            
            # Initialize Airtable integration if credentials are available
            airtable_settings = config.get_airtable_settings()
            if airtable_settings["api_key"] and airtable_settings["base_id"]:
                self.airtable_ai = AirtableAIIntegration(
                    airtable_settings["api_key"],
                    airtable_settings["base_id"],
                    self.ai_service
                )
                logger.info("Airtable AI integration initialized successfully")
            else:
                logger.warning("Airtable credentials not found. Airtable integration disabled.")
            
        except Exception as e:
            logger.error(f"Error initializing services: {e}")
            raise
    
    def load_sample_data(self):
        """Load sample project data"""
        try:
            sample_file = Path(__file__).parent.parent / "exports" / "sample-data" / "sample-project.json"
            if sample_file.exists():
                with open(sample_file, 'r') as f:
                    self.sample_data = json.load(f)
                logger.info("Sample data loaded successfully")
            else:
                logger.error("Sample data file not found")
                raise FileNotFoundError("Sample data file not found")
        except Exception as e:
            logger.error(f"Error loading sample data: {e}")
            raise
    
    def demo_ai_template_generation(self):
        """Demonstrate AI template generation with sample data"""
        try:
            if not self.sample_data:
                self.load_sample_data()
            
            # Process project data
            project_data = self.ai_service.process_project_data(self.sample_data)
            logger.info(f"Processing project: {project_data.project_name}")
            
            # Generate all templates
            templates = self.ai_service.generate_all_templates(project_data)
            
            # Display results
            print("\n" + "="*60)
            print("AI TEMPLATE GENERATION DEMO")
            print("="*60)
            
            for template_name, template in templates.items():
                print(f"\n📄 {template_name.upper().replace('_', ' ')}")
                print("-" * 40)
                print(f"Categories: {len(template.categories)}")
                print(f"Parameters: {len(template.parameters)}")
                print(f"Pre-populated sections: {len(template.pre_populated_content)}")
                
                # Show sample content
                if template.pre_populated_content:
                    first_section = list(template.pre_populated_content.keys())[0]
                    sample_content = template.pre_populated_content[first_section]
                    print(f"Sample content ({first_section}): {sample_content[:100]}...")
            
            # Export templates
            output_file = Path(__file__).parent.parent / "exports" / "ai-generated-templates.json"
            self.ai_service.export_templates_to_json(templates, str(output_file))
            print(f"\n✅ Templates exported to: {output_file}")
            
            return templates
            
        except Exception as e:
            logger.error(f"Error in AI template generation demo: {e}")
            raise
    
    def demo_project_summary(self):
        """Demonstrate AI project summary generation"""
        try:
            if not self.sample_data:
                self.load_sample_data()
            
            project_data = self.ai_service.process_project_data(self.sample_data)
            
            # Generate project summary
            summary_prompt = f"""
            Provide a comprehensive project summary for:
            
            Project: {project_data.project_name}
            Type: {project_data.project_type}
            Budget: ${project_data.budget:,.2f}
            Duration: {project_data.duration_days} days
            Objectives: {project_data.objectives}
            
            Number of Risks: {len(project_data.risks)}
            Number of Milestones: {len(project_data.milestones)}
            Number of Stakeholders: {len(project_data.stakeholders)}
            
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
            
            # Display summary
            print("\n" + "="*60)
            print("AI PROJECT SUMMARY")
            print("="*60)
            
            print(f"\n📋 PROJECT OVERVIEW")
            print(summary.get("project_overview", "No overview available"))
            
            print(f"\n⚠️  RISK SUMMARY")
            print(summary.get("risk_summary", "No risk summary available"))
            
            print(f"\n📅 TIMELINE SUMMARY")
            print(summary.get("timeline_summary", "No timeline summary available"))
            
            print(f"\n👥 STAKEHOLDER SUMMARY")
            print(summary.get("stakeholder_summary", "No stakeholder summary available"))
            
            print(f"\n💡 RECOMMENDATIONS")
            recommendations = summary.get("recommendations", [])
            for i, rec in enumerate(recommendations, 1):
                print(f"{i}. {rec}")
            
            print(f"\n📊 KEY METRICS")
            metrics = summary.get("key_metrics", {})
            for key, value in metrics.items():
                print(f"  {key.replace('_', ' ').title()}: {value}")
            
            return summary
            
        except Exception as e:
            logger.error(f"Error in project summary demo: {e}")
            raise
    
    def demo_airtable_integration(self):
        """Demonstrate Airtable integration (if available)"""
        if not self.airtable_ai:
            print("\n❌ Airtable integration not available. Please set AIRTABLE_API_KEY and AIRTABLE_BASE_ID environment variables.")
            return
        
        try:
            print("\n" + "="*60)
            print("AIRTABLE INTEGRATION DEMO")
            print("="*60)
            
            # This would require actual Airtable credentials and project IDs
            print("To test Airtable integration:")
            print("1. Set AIRTABLE_API_KEY environment variable")
            print("2. Set AIRTABLE_BASE_ID environment variable")
            print("3. Create AI_Templates table in your Airtable base")
            print("4. Provide a valid project record ID")
            
            # Example code (commented out as it requires real credentials)
            """
            project_id = "rec1234567890"  # Replace with actual project ID
            
            # Generate templates for project
            templates = self.airtable_ai.generate_ai_templates_for_project(project_id)
            
            # Save to Airtable
            self.airtable_ai.save_ai_templates_to_airtable(project_id, templates)
            
            # Get project summary
            summary = self.airtable_ai.get_project_ai_summary(project_id)
            
            print(f"✅ Successfully processed project {project_id}")
            print(f"Generated {len(templates)} templates")
            """
            
        except Exception as e:
            logger.error(f"Error in Airtable integration demo: {e}")
            raise
    
    def run_full_demo(self):
        """Run complete AI integration demo"""
        try:
            print("🚀 Starting AI Integration Demo for Master Planning Tool")
            print("="*60)
            
            # Initialize services
            self.initialize_services()
            
            # Run demos
            self.demo_ai_template_generation()
            self.demo_project_summary()
            self.demo_airtable_integration()
            
            print("\n✅ Demo completed successfully!")
            
        except Exception as e:
            logger.error(f"Demo failed: {e}")
            sys.exit(1)

def main():
    """Main function with command-line interface"""
    parser = argparse.ArgumentParser(
        description="AI Integration for Master Planning Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --demo                    # Run full demo
  python main.py --templates               # Generate AI templates only
  python main.py --summary                 # Generate project summary only
  python main.py --airtable                # Test Airtable integration
  python main.py --config                  # Show configuration
        """
    )
    
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run complete AI integration demo"
    )
    
    parser.add_argument(
        "--templates",
        action="store_true",
        help="Generate AI templates from sample data"
    )
    
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Generate AI project summary"
    )
    
    parser.add_argument(
        "--airtable",
        action="store_true",
        help="Test Airtable integration"
    )
    
    parser.add_argument(
        "--config",
        action="store_true",
        help="Show current configuration"
    )
    
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validate configuration"
    )
    
    args = parser.parse_args()
    
    # Show configuration
    if args.config:
        print("🔧 CURRENT CONFIGURATION")
        print("="*40)
        print(f"AI Model: {config.ai.model}")
        print(f"AI Max Tokens: {config.ai.max_tokens}")
        print(f"AI Temperature: {config.ai.temperature}")
        print(f"Airtable Base ID: {config.airtable.base_id}")
        print(f"Document Output Format: {config.documents.output_format}")
        return
    
    # Validate configuration
    if args.validate:
        if config.validate():
            print("✅ Configuration is valid")
        else:
            print("❌ Configuration has errors")
            sys.exit(1)
        return
    
    # Initialize demo
    demo = AIIntegrationDemo()
    
    try:
        # Run specific demos
        if args.templates:
            demo.initialize_services()
            demo.demo_ai_template_generation()
        elif args.summary:
            demo.initialize_services()
            demo.demo_project_summary()
        elif args.airtable:
            demo.initialize_services()
            demo.demo_airtable_integration()
        elif args.demo:
            demo.run_full_demo()
        else:
            # Default: run full demo
            demo.run_full_demo()
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Demo failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 