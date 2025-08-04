# mock_mcp_atlassian.py
from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

@app.route("/mcp", methods=["POST"])
def mcp_message():
    msg = request.get_json()
    resp = {
        "jsonrpc": "2.0",
        "id": msg.get("id")
    }
    method = msg.get("method")
    params = msg.get("params", {})

    if method == "list_tools":
        resp["result"] = {
            "tools": [
                {"name": "confluence_search", "description": "Search Confluence by CQL"},
                {"name": "jira_get_issue", "description": "Get a Jira issue by key"},
                {"name": "jira_search", "description": "Search Jira using JQL"}
            ]
        }

    elif method == "confluence_search":
        query = params.get("query", "")
        resp["result"] = {
            "results": [
                {
                    "id": "CONF-001",
                    "title": f"Engineering Onboarding Guide",
                    "url": "https://mock-confluence.local/wiki/CONF-001",
                    "excerpt": "Welcome to the engineering team! This guide will help you get started."
                },
                {
                    "id": "CONF-002",
                    "title": f"How to deploy the API service",
                    "url": "https://mock-confluence.local/wiki/CONF-002",
                    "excerpt": "Steps to deploy the backend API to production."
                }
            ],
            "query": query
        }

    elif method == "jira_get_issue":
        issue_key = params.get("issue_key", "MOCK-000")
        resp["result"] = {
            "issue": {
                "key": issue_key,
                "fields": {
                    "summary": "User cannot login after recent update",
                    "description": "Login fails with 500 error after last backend deployment.",
                    "status": {"name": "In Progress"},
                    "assignee": {"displayName": "Alice Johnson"},
                    "priority": {"name": "High"},
                    "created": "2025-07-01T10:15:00Z"
                }
            }
        }

    elif method == "jira_search":
        jql = params.get("jql", "")
        resp["result"] = {
            "jql": jql,
            "issues": [
                {
                    "key": "SUP-101",
                    "fields": {
                        "summary": "Password reset email not sent",
                        "status": {"name": "Open"},
                        "assignee": {"displayName": "Bob Smith"},
                        "priority": {"name": "Medium"},
                        "created": "2025-06-20T08:30:00Z"
                    }
                },
                {
                    "key": "SUP-102",
                    "fields": {
                        "summary": "API returns 403 for admin user",
                        "status": {"name": "To Do"},
                        "assignee": {"displayName": "Charlie Brown"},
                        "priority": {"name": "High"},
                        "created": "2025-06-25T11:00:00Z"
                    }
                }
            ]
        }

    else:
        resp["error"] = {
            "code": -32601,
            "message": f"Unknown method '{method}'"
        }

    return jsonify(resp)

@app.route("/mcp", methods=["GET"])
def mcp_streamable_init():
    return "MCP mock server ready", 200

if __name__ == "__main__":
    app.run(port=9000)
