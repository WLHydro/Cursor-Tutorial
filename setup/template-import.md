# Template Import Guide

## Overview
This guide explains how to import your existing project management templates into the Master Planning Tool system.

## Template Types to Import

### 1. Document Templates
- Project Charter templates
- Risk Register templates
- WBS templates
- Schedule templates
- Cost estimate templates
- Procurement templates
- Change management templates
- Lessons learned templates

### 2. Data Collection Forms
- Project information forms
- Stakeholder contact forms
- Risk assessment forms
- Milestone tracking forms

## Import Process

### Step 1: Template Inventory
1. **Gather all existing templates** from your organization
2. **Categorize templates** by type and purpose
3. **Identify key fields** that need to be captured
4. **Note any specific formatting** or branding requirements

### Step 2: Template Analysis
For each template, document:
- **Purpose**: What is this template used for?
- **Key Fields**: What information does it collect?
- **Format**: Word, Excel, PDF, or other?
- **Branding**: Company logos, colors, fonts?
- **Calculations**: Any formulas or automated fields?
- **Dependencies**: Does it reference other documents?

### Step 3: Airtable Field Mapping
Map your template fields to Airtable fields:

#### Example: Project Charter Template
| Template Field | Airtable Field | Field Type |
|----------------|----------------|------------|
| Project Name | Project Name | Single line text |
| Project Manager | Project Manager | Single line text |
| Start Date | Start Date | Date |
| End Date | End Date | Date |
| Budget | Budget | Currency |
| Objectives | Objectives | Long text |
| Scope | Scope | Long text |

### Step 4: Google Docs Integration
1. **Create Google Docs templates** based on your existing templates
2. **Set up merge fields** that connect to Airtable data
3. **Maintain formatting** and branding from original templates
4. **Test document generation** with sample data

### Step 5: Export Templates
1. **MS Project Export**: Create CSV format compatible with MS Project
2. **Primavera Export**: Create XML format for Primavera import
3. **Excel Reports**: Generate Excel files with your organization's format
4. **PDF Reports**: Create branded PDF reports

## Template Categories

### Project Charter Templates
**Purpose**: Formal project authorization document

**Key Sections**:
- Project Overview
- Business Case
- Objectives and Success Criteria
- Scope Statement
- Stakeholder List
- Budget and Timeline
- Risk Assessment
- Approval Signatures

**Import Process**:
1. Create Google Doc template with merge fields
2. Set up Airtable form for data collection
3. Configure automation to generate document
4. Add approval workflow

### Risk Register Templates
**Purpose**: Comprehensive risk tracking and management

**Key Sections**:
- Risk ID and Description
- Probability and Impact Assessment
- Risk Score Matrix
- Mitigation Strategies
- Risk Owner and Due Dates
- Status Tracking

**Import Process**:
1. Create risk assessment form in Airtable
2. Set up risk scoring calculations
3. Create risk register report template
4. Configure risk dashboard views

### WBS Templates
**Purpose**: Work breakdown structure with cost mapping

**Key Sections**:
- WBS Hierarchy
- Cost Account Mapping
- Resource Assignments
- Duration Estimates
- Dependencies

**Import Process**:
1. Create WBS table structure in Airtable
2. Set up parent-child relationships
3. Create WBS export for MS Project/Primavera
4. Build cost account mapping

### Schedule Templates
**Purpose**: Project scheduling and timeline management

**Key Sections**:
- Activity List
- Duration Estimates
- Dependencies
- Resource Requirements
- Critical Path Analysis

**Import Process**:
1. Create schedule table in Airtable
2. Set up predecessor/successor relationships
3. Create Gantt chart views
4. Configure schedule export formats

### Cost Tracking Templates
**Purpose**: Budget management and cost control

**Key Sections**:
- Cost Breakdown Structure
- Budget vs Actual Tracking
- Variance Analysis
- Cost Forecasting
- Change Impact Assessment

**Import Process**:
1. Create cost tracking tables
2. Set up budget calculations
3. Create cost reports and dashboards
4. Configure variance alerts

## Automation Setup

### Zapier Workflows
1. **New Project Created** → Generate Project Charter
2. **Risk Added** → Update Risk Register
3. **Milestone Completed** → Send Notification
4. **Cost Variance Detected** → Alert Project Manager
5. **Change Request Submitted** → Create Change Log Entry

### Document Generation
1. **Project Charter**: Auto-generate from Airtable data
2. **Risk Register**: Update automatically as risks are added
3. **WBS Report**: Generate hierarchical structure
4. **Schedule Report**: Create timeline summary
5. **Cost Report**: Generate budget vs actual analysis

## Branding and Formatting

### Company Branding
1. **Logo Integration**: Add company logo to all templates
2. **Color Scheme**: Apply company colors consistently
3. **Font Selection**: Use company standard fonts
4. **Header/Footer**: Add company contact information

### Template Customization
1. **Field Labels**: Use company terminology
2. **Required Fields**: Mark mandatory information
3. **Validation Rules**: Add data validation
4. **Help Text**: Include field descriptions

## Testing and Validation

### Template Testing
1. **Data Entry**: Test all form fields
2. **Document Generation**: Verify output formatting
3. **Export Formats**: Test MS Project/Primavera exports
4. **Calculations**: Verify all formulas work correctly

### User Acceptance Testing
1. **End User Review**: Have actual users test the system
2. **Feedback Collection**: Gather improvement suggestions
3. **Iteration**: Make adjustments based on feedback
4. **Final Approval**: Get stakeholder sign-off

## Maintenance and Updates

### Template Version Control
1. **Version Tracking**: Keep track of template versions
2. **Change Log**: Document all modifications
3. **Backup System**: Maintain backup copies
4. **Rollback Process**: Ability to revert changes

### Continuous Improvement
1. **User Feedback**: Regular feedback collection
2. **Usage Analytics**: Track template usage
3. **Process Optimization**: Identify improvement opportunities
4. **Template Evolution**: Update based on changing needs

## Next Steps
1. Complete template inventory
2. Begin field mapping process
3. Set up Google Docs integration
4. Configure automation workflows
5. Test with sample data 