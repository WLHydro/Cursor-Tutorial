# Airtable Setup Guide for Master Planning Tool

## Step 1: Create Airtable Account
1. Go to [airtable.com](https://airtable.com)
2. Sign up for a free account
3. Choose the "Free" plan to start (upgrade later if needed)

## Step 2: Create New Base
1. Click "Add a base"
2. Choose "Start from scratch"
3. Name it "Master Planning Tool"
4. Add description: "Comprehensive project management system"

## Step 3: Core Tables Structure

### Table 1: Projects
**Purpose**: Main project information and charter details

**Fields**:
- Project Name (Single line text)
- Project Manager (Single line text)
- Start Date (Date)
- End Date (Date)
- Project Status (Single select: Planning, Active, On Hold, Completed, Cancelled)
- Budget (Currency)
- Objectives (Long text)
- Scope (Long text)
- Success Criteria (Long text)
- Physical Location (Single line text)
- Project Type (Single select: Construction, IT, Manufacturing, etc.)
- Priority (Single select: Low, Medium, High, Critical)
- Created Date (Date, auto-generated)
- Last Modified (Date, auto-generated)

### Table 2: Risks
**Purpose**: Risk register and management

**Fields**:
- Risk ID (Formula: "R" + {Record ID})
- Project (Link to Projects table)
- Risk Description (Long text)
- Risk Category (Single select: Technical, Schedule, Cost, Resource, External, etc.)
- Probability (Single select: Very Low, Low, Medium, High, Very High)
- Impact (Single select: Very Low, Low, Medium, High, Very High)
- Risk Score (Formula: Probability + Impact)
- Risk Status (Single select: Identified, Assessed, Mitigated, Closed)
- Mitigation Strategy (Long text)
- Assigned To (Single line text)
- Due Date (Date)
- Cost Impact (Currency)
- Schedule Impact (Number - days)

### Table 3: Milestones
**Purpose**: Project milestone tracking

**Fields**:
- Milestone ID (Formula: "M" + {Record ID})
- Project (Link to Projects table)
- Milestone Name (Single line text)
- Description (Long text)
- Planned Date (Date)
- Actual Date (Date)
- Status (Single select: Not Started, In Progress, Completed, Delayed)
- Dependencies (Long text)
- Responsible Party (Single line text)
- Completion Criteria (Long text)

### Table 4: Stakeholders
**Purpose**: Stakeholder management and organization chart

**Fields**:
- Stakeholder ID (Formula: "S" + {Record ID})
- Project (Link to Projects table)
- Name (Single line text)
- Role (Single line text)
- Organization (Single line text)
- Department (Single line text)
- Contact Email (Email)
- Contact Phone (Phone)
- Stakeholder Type (Single select: Internal, External, Client, Vendor, etc.)
- Influence Level (Single select: Low, Medium, High, Critical)
- Interest Level (Single select: Low, Medium, High, Critical)
- Communication Preferences (Long text)
- Reporting Requirements (Long text)

### Table 5: WBS (Work Breakdown Structure)
**Purpose**: Work breakdown structure and cost account mapping

**Fields**:
- WBS ID (Formula: "WBS" + {Record ID})
- Project (Link to Projects table)
- WBS Code (Single line text)
- Description (Long text)
- Level (Number)
- Parent WBS (Link to same table)
- Cost Account (Single line text)
- Responsible Party (Single line text)
- Estimated Hours (Number)
- Actual Hours (Number)
- Estimated Cost (Currency)
- Actual Cost (Currency)
- Start Date (Date)
- End Date (Date)
- Status (Single select: Not Started, In Progress, Completed)

### Table 6: Schedule Activities
**Purpose**: Detailed project scheduling

**Fields**:
- Activity ID (Formula: "A" + {Record ID})
- Project (Link to Projects table)
- WBS Item (Link to WBS table)
- Activity Name (Single line text)
- Description (Long text)
- Predecessors (Long text)
- Successors (Long text)
- Planned Start (Date)
- Planned End (Date)
- Actual Start (Date)
- Actual End (Date)
- Duration (Number - days)
- Resource Requirements (Long text)
- Status (Single select: Not Started, In Progress, Completed, Delayed)

### Table 7: Cost Items
**Purpose**: Cost tracking and estimation

**Fields**:
- Cost ID (Formula: "C" + {Record ID})
- Project (Link to Projects table)
- WBS Item (Link to WBS table)
- Cost Category (Single select: Labor, Materials, Equipment, Subcontractor, etc.)
- Description (Long text)
- Unit (Single line text)
- Quantity (Number)
- Unit Cost (Currency)
- Estimated Total (Currency)
- Actual Total (Currency)
- Variance (Currency)
- Vendor (Single line text)
- Purchase Order (Single line text)

### Table 8: Procurement
**Purpose**: Procurement and contract management

**Fields**:
- Procurement ID (Formula: "P" + {Record ID})
- Project (Link to Projects table)
- Item/Service (Single line text)
- Description (Long text)
- Procurement Type (Single select: Goods, Services, Works)
- Vendor (Single line text)
- Contract Value (Currency)
- Contract Start (Date)
- Contract End (Date)
- Status (Single select: Planning, RFQ, Awarded, In Progress, Completed)
- Contract Manager (Single line text)
- Payment Terms (Long text)
- Performance Criteria (Long text)

### Table 9: Change Requests
**Purpose**: Change management and tracking

**Fields**:
- Change ID (Formula: "CR" + {Record ID})
- Project (Link to Projects table)
- Change Title (Single line text)
- Description (Long text)
- Requested By (Single line text)
- Request Date (Date)
- Change Type (Single select: Scope, Schedule, Cost, Quality, etc.)
- Impact Assessment (Long text)
- Cost Impact (Currency)
- Schedule Impact (Number - days)
- Status (Single select: Submitted, Under Review, Approved, Rejected, Implemented)
- Approved By (Single line text)
- Approval Date (Date)
- Implementation Date (Date)

### Table 10: Lessons Learned
**Purpose**: Lessons learned documentation

**Fields**:
- Lesson ID (Formula: "LL" + {Record ID})
- Project (Link to Projects table)
- Category (Single select: Technical, Process, Communication, Risk, etc.)
- Lesson Title (Single line text)
- Description (Long text)
- What Went Well (Long text)
- What Could Be Improved (Long text)
- Recommendations (Long text)
- Applicable to Future Projects (Checkbox)
- Submitted By (Single line text)
- Date Submitted (Date)
- Status (Single select: Draft, Reviewed, Approved, Archived)

## Step 4: Create Views

### Dashboard Views
1. **Project Overview**: Grid view showing all projects with key metrics
2. **Active Projects**: Filtered view of active projects only
3. **Risk Dashboard**: All risks with status and scores
4. **Milestone Tracker**: Upcoming and overdue milestones
5. **Stakeholder Directory**: All stakeholders organized by project

### Form Views
1. **Project Charter Form**: Form view for project creation
2. **Risk Entry Form**: Form for adding new risks
3. **Stakeholder Entry Form**: Form for adding stakeholders

## Step 5: Set Up Relationships
1. Link all tables to the Projects table
2. Set up rollup fields for summary calculations
3. Create lookup fields for related information

## Step 6: Add Sample Data
1. Create 2-3 sample projects
2. Add sample risks, milestones, and stakeholders
3. Test all relationships and calculations

## Next Steps
1. Complete this setup
2. Move to template import guide
3. Set up automation workflows
4. Create user training materials 