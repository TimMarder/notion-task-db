# Life Tasks - Notion Database

A centralized, aesthetically organized task management system across all your life categories: Goldman Sachs, Rearc, Nobile Tech, ElTech Development, Personal, Finance, and more.

## Features

✅ **Multi-Category Support**
- Goldman Sachs
- Rearc
- Nobile Tech
- ElTech Development (Real Estate)
- Personal
- Finance
- Health/Fitness
- Other

✅ **Smart Organization**
- Status tracking: Todo, In Progress, Blocked, Done, On Hold
- Priority levels: Critical, High, Medium, Low
- Due dates and completion tracking
- Time estimation for planning
- Flexible tags for additional organization

✅ **Collaboration Ready**
- "Assigned To" field for delegating tasks to team members
- Comment threads for discussion
- Shared access for collaborators

✅ **Clean, Minimal Design**
- Not overwhelming with columns
- Essential fields only
- Color-coded for quick scanning
- Customizable views (Gallery, List, Board, Timeline)

## Setup

### Prerequisites

1. **Notion Account** with access to create databases
2. **Notion API Key** (from https://notion.so/my-integrations)
3. **Parent Page ID** (where the database will be created)

### Step 1: Get Your API Key

1. Go to https://notion.so/my-integrations
2. Create a new integration:
   - Name: "Tim's Task Bot" (or whatever you prefer)
   - Associated workspace: Select your workspace
   - Submit
3. Copy the "Internal Integration Token" (starts with `ntn_` or `secret_`)

### Step 2: Find Your Parent Page ID

You can create a new page or use an existing one:

1. Go to the page in Notion where you want the database
2. Copy the URL: `https://notion.so/xxxxx-xxxxx-xxxxx-xxxxx-xxxxx`
3. The ID is the last segment (without dashes if Notion includes them)

### Step 3: Run Setup

```bash
python3 setup.py
```

The script will prompt you for:
- Your Notion API Key
- Your Parent Page ID

It will then:
1. ✅ Create the "Life Tasks" database
2. ✅ Configure all columns and options
3. ✅ Save your database ID to `config.json`

### Step 4: Add Collaborators

Once the database is created:

1. Open the "Life Tasks" database in Notion
2. Click the "Share" button (top right)
3. Invite your collaborators
4. They can now view, edit, and assign tasks

## Database Schema

### Required Fields

| Field | Type | Purpose |
|-------|------|---------|
| **Task** | Title | The task name/description |
| **Status** | Select | Where is this task? (Todo, In Progress, etc.) |

### Recommended Fields

| Field | Type | Purpose |
|-------|------|---------|
| **Category** | Multi-Select | Which life area? (Goldman, Rearc, Personal, etc.) |
| **Priority** | Select | How urgent? (Critical, High, Medium, Low) |
| **Due Date** | Date | When is it due? |
| **Assigned To** | People | Who is responsible? |
| **Time Estimate** | Select | How long will it take? |

### Optional Fields

| Field | Type | Purpose |
|-------|------|---------|
| **Tags** | Multi-Select | Additional labels (urgent, meeting, code, etc.) |
| **Description** | Rich Text | Detailed explanation |
| **Completed Date** | Date | When was it actually finished? |
| **Notes** | Rich Text | Additional context or updates |

## Using the Database

### Adding a Task

1. Click "+ New" in the database
2. Fill in at least "Task" and "Status"
3. Optionally add Category, Priority, Due Date, Assigned To
4. Click "Create"

### Common Workflows

**Planning Weekly Tasks:**
1. Filter by Category (e.g., "Rearc" or "Personal")
2. View by "Due Date" timeline
3. Estimate time for each task
4. Assign to yourself or others

**Tracking Urgent Work:**
1. Filter by Priority: "Critical" or "High"
2. Sort by Due Date: earliest first
3. Move to "In Progress" as you start

**Collaborating:**
1. Assign task to team member in "Assigned To"
2. Use Notion comments for discussion
3. Move to "Done" when complete
4. Track "Completed Date" for retrospectives

### Custom Views

You can create different views for different purposes:

1. **Board View** (Kanban) - Organize by Status
2. **Calendar View** - Show by Due Date
3. **Gallery View** - Visual overview
4. **List View** - Detailed with all columns

Each view can have its own filters and sorting.

## API Usage (Advanced)

If you want to add tasks programmatically, use the Notion API:

```bash
NOTION_KEY="your_api_key"
DB_ID=$(cat config.json | jq -r '.database_id')

curl -X POST "https://api.notion.com/v1/pages" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d '{
    "parent": {"database_id": "'$DB_ID'"},
    "properties": {
      "Task": {"title": [{"text": {"content": "My New Task"}}]},
      "Status": {"select": {"name": "Todo"}},
      "Category": {"multi_select": [{"name": "Personal"}]},
      "Priority": {"select": {"name": "High"}}
    }
  }'
```

## Customization

### Change Colors

Edit the `setup.py` file to customize:
- Option colors: Change `"color": "red"` to other values (blue, green, purple, yellow, orange, pink, brown, gray)
- Option names: Add/remove status options, categories, priorities

### Add More Categories

In `setup.py`, find the "Category" section and add new options:

```python
"Category": {
    "multi_select": {
        "options": [
            {"name": "Goldman Sachs", "color": "purple"},
            {"name": "Your New Category", "color": "blue"},  # Add here
            # ... rest
        ]
    }
}
```

Then run setup again (or manually add in Notion UI).

### Reorganize Columns

Edit the "properties" dict in `setup.py` to reorder fields. The order they appear in the file will be the order in the database view.

## Troubleshooting

**"Failed to create database" error**

1. Check your API key is correct (starts with `ntn_` or `secret_`)
2. Make sure your integration has access to your workspace
3. Verify the parent page ID is correct (copy from URL)
4. Check you have permission to create databases in that workspace

**Database created but I don't see it**

1. Go to your parent page in Notion
2. Refresh the page
3. The "Life Tasks" database should appear

**Want to re-run setup?**

1. Delete the old "Life Tasks" database in Notion
2. Run `python3 setup.py` again with the same parent page

## What's Next?

1. ✅ Run setup.py and create the database
2. ✅ Add your first tasks
3. ✅ Invite collaborators
4. ✅ Customize views to fit your workflow
5. ✅ Use as your daily task management system

---

**Questions?** Check the README or refer to the Notion API docs: https://developers.notion.com

**Last Updated:** 2026-02-05  
**Status:** Production Ready
