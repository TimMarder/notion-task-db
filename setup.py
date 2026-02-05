#!/usr/bin/env python3
"""
Notion Task Management Database Setup
Creates a comprehensive task database with categories, priorities, and collaboration support.
"""

import requests
import json
import sys
from datetime import datetime

# Configuration
NOTION_API_VERSION = "2025-09-03"

def setup_notion_db(api_key, parent_page_id):
    """
    Create the main task management database in Notion.
    
    Args:
        api_key: Notion API key (starts with 'ntn_' or 'secret_')
        parent_page_id: UUID of the parent page where database will be created
    
    Returns:
        Database ID if successful, None otherwise
    """
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Notion-Version": NOTION_API_VERSION,
        "Content-Type": "application/json"
    }
    
    # Database schema definition
    database_payload = {
        "parent": {"page_id": parent_page_id},
        "title": [{"text": {"content": "Life Tasks"}}],
        "description": [{"text": {"content": "Centralized task management across all life categories"}}],
        "properties": {
            # Required: Task title
            "Task": {
                "title": {}
            },
            # Status: where is this task?
            "Status": {
                "select": {
                    "options": [
                        {"name": "Todo", "color": "blue"},
                        {"name": "In Progress", "color": "yellow"},
                        {"name": "Blocked", "color": "red"},
                        {"name": "Done", "color": "green"},
                        {"name": "On Hold", "color": "gray"}
                    ]
                }
            },
            # Category: which area of life?
            "Category": {
                "multi_select": {
                    "options": [
                        {"name": "Goldman Sachs", "color": "purple"},
                        {"name": "Rearc", "color": "pink"},
                        {"name": "Nobile Tech", "color": "brown"},
                        {"name": "ElTech Development", "color": "orange"},
                        {"name": "Personal", "color": "blue"},
                        {"name": "Finance", "color": "green"},
                        {"name": "Health/Fitness", "color": "red"},
                        {"name": "Other", "color": "gray"}
                    ]
                }
            },
            # Priority: how urgent?
            "Priority": {
                "select": {
                    "options": [
                        {"name": "Critical", "color": "red"},
                        {"name": "High", "color": "orange"},
                        {"name": "Medium", "color": "yellow"},
                        {"name": "Low", "color": "blue"}
                    ]
                }
            },
            # Due Date: when is it due?
            "Due Date": {
                "date": {}
            },
            # Assigned To: who is responsible? (for collaboration)
            "Assigned To": {
                "people": {}
            },
            # Time Estimate: how long will it take?
            "Time Estimate": {
                "select": {
                    "options": [
                        {"name": "15 min", "color": "gray"},
                        {"name": "30 min", "color": "gray"},
                        {"name": "1 hour", "color": "blue"},
                        {"name": "2-4 hours", "color": "yellow"},
                        {"name": "1 day", "color": "orange"},
                        {"name": "2-3 days", "color": "red"},
                        {"name": "1+ week", "color": "purple"}
                    ]
                }
            },
            # Tags: additional flexible labeling
            "Tags": {
                "multi_select": {
                    "options": [
                        {"name": "urgent", "color": "red"},
                        {"name": "meeting", "color": "blue"},
                        {"name": "code", "color": "gray"},
                        {"name": "documentation", "color": "blue"},
                        {"name": "review", "color": "yellow"},
                        {"name": "planning", "color": "purple"},
                        {"name": "follow-up", "color": "orange"}
                    ]
                }
            },
            # Description: detailed notes
            "Description": {
                "rich_text": {}
            },
            # Completed Date: when was it actually done?
            "Completed Date": {
                "date": {}
            },
            # Notes: additional context
            "Notes": {
                "rich_text": {}
            },
            # Created: auto-timestamp
            "Created": {
                "created_time": {}
            },
            # Updated: auto-timestamp
            "Updated": {
                "last_edited_time": {}
            }
        }
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/data_sources",
            headers=headers,
            json=database_payload
        )
        
        if response.status_code == 200:
            db_info = response.json()
            database_id = db_info.get("id")
            print(f"✅ Database created successfully!")
            print(f"   Database ID: {database_id}")
            print(f"   Data Source ID: {db_info.get('data_source_id', database_id)}")
            return database_id
        else:
            print(f"❌ Failed to create database")
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return None


def main():
    """Main setup flow."""
    
    print("=" * 60)
    print("Notion Task Management Database Setup")
    print("=" * 60)
    print()
    
    # Get API key
    api_key = input("Enter your Notion API Key (ntn_... or secret_...): ").strip()
    if not api_key:
        print("❌ API key is required")
        sys.exit(1)
    
    # Get parent page
    parent_page_id = input("Enter your Parent Page ID (UUID): ").strip()
    if not parent_page_id:
        print("❌ Parent page ID is required")
        sys.exit(1)
    
    print()
    print("Creating database with the following structure:")
    print("  • Task (title)")
    print("  • Status (todo, in progress, done, blocked, on hold)")
    print("  • Category (Goldman, Rearc, Nobile Tech, ElTech, Personal, Finance, Health/Fitness, Other)")
    print("  • Priority (Critical, High, Medium, Low)")
    print("  • Due Date")
    print("  • Assigned To (for collaborators)")
    print("  • Time Estimate")
    print("  • Tags")
    print("  • Description")
    print("  • Completed Date")
    print("  • Notes")
    print()
    
    db_id = setup_notion_db(api_key, parent_page_id)
    
    if db_id:
        print()
        print("✅ Setup complete!")
        print()
        print("Next steps:")
        print("  1. Save your database ID: " + db_id)
        print("  2. Open Notion and find 'Life Tasks' database")
        print("  3. Adjust view/filters as needed")
        print("  4. Add collaborators by inviting them to share")
        print()
        
        # Save config
        config = {
            "created": datetime.now().isoformat(),
            "database_id": db_id,
            "parent_page_id": parent_page_id,
            "api_key_used": "***" + api_key[-4:] if len(api_key) > 4 else "***"
        }
        
        with open("config.json", "w") as f:
            json.dump(config, f, indent=2)
        print("  ℹ️  Config saved to config.json")
    else:
        print("❌ Setup failed. Please check your API key and parent page ID.")
        sys.exit(1)


if __name__ == "__main__":
    main()
