"""
Tools for Deep Research Agent
All research tools organized in one place
"""

import os
import json
from datetime import datetime
from typing import Dict, Any


class WebSearchTool:
    """Web search tool for information gathering"""
    
    def __init__(self):
        self.name = "web_search_tool"
        self.description = "Search for current information on the web"
    
    def search_web(self, query: str) -> str:
        """Search for information on the web"""
        print(f"    Searching web for: {query}")
        
        # Simulated comprehensive search results
        results = {
            "query": query,
            "results": [
                {
                    "title": f"Comprehensive Guide to {query}",
                    "url": f"https://research.example.com/{query.replace(' ', '-')}",
                    "snippet": f"In-depth analysis of {query} covering latest developments, key concepts, applications, and future trends.",
                    "source": "Research Database",
                    "relevance": "high",
                    "date": "2024-01-15"
                },
                {
                    "title": f"Expert Analysis: {query}",
                    "url": f"https://experts.example.com/{query.replace(' ', '-')}",
                    "snippet": f"Leading experts discuss {query}, providing insights into current challenges and opportunities.",
                    "source": "Expert Network",
                    "relevance": "high",
                    "date": "2024-01-10"
                },
                {
                    "title": f"Recent Developments in {query}",
                    "url": f"https://news.example.com/{query.replace(' ', '-')}",
                    "snippet": f"Latest news and breakthroughs in {query} from industry leaders and researchers.",
                    "source": "Tech News",
                    "relevance": "medium",
                    "date": "2024-01-12"
                }
            ],
            "related_queries": [
                f"{query} applications",
                f"{query} challenges", 
                f"{query} future trends",
                f"{query} best practices"
            ]
        }
        
        return json.dumps(results, indent=2)


class FileManagementTool:
    """File management tool for organizing research data"""
    
    def __init__(self, base_path: str = "./research_data"):
        self.name = "file_management_tool"
        self.description = "Save and manage research files and documents"
        self.base_path = base_path
        os.makedirs(base_path, exist_ok=True)
    
    def save_research_file(self, filename: str, content: str) -> str:
        """Save research content to a file"""
        try:
            filepath = os.path.join(self.base_path, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"    Saved file: {filename}")
            return f"Research file saved: {filename}"
            
        except Exception as e:
            return f"Error saving file: {e}"
    
    def save_file(self, filename: str, content: str) -> str:
        """Save file directly"""
        return self.save_research_file(filename, content)


class MemoryTool:
    """Memory tool for storing and retrieving research insights"""
    
    def __init__(self, memory_file: str = "./research_data/deep_memory.json"):
        self.name = "memory_tool"
        self.description = "Store and retrieve research insights and findings"
        self.memory_file = memory_file
        self.memory_data = self._load_memory()
    
    def store_insight(self, insight: str, category: str = "general") -> str:
        """Store a research insight in memory"""
        try:
            entry = {
                "insight": insight,
                "category": category,
                "timestamp": datetime.now().isoformat()
            }
            self.memory_data["insights"].append(entry)
            self._save_memory()
            
            print(f"    Stored insight in {category} category")
            return f"Insight stored in {category} category"
            
        except Exception as e:
            return f"Error storing insight: {e}"
    
    def _load_memory(self) -> dict:
        """Load memory from file"""
        try:
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Warning: Could not load memory: {e}")
        
        return {
            "research_sessions": [],
            "insights": [],
            "created": datetime.now().isoformat()
        }
    
    def save_research_session(self, query: str, summary: str, report_file: str):
        """Save research session to memory"""
        entry = {
            "query": query,
            "summary": summary,
            "report_file": report_file,
            "timestamp": datetime.now().isoformat()
        }
        
        self.memory_data["research_sessions"].append(entry)
        self._save_memory()
    
    def _save_memory(self):
        """Save memory to file"""
        try:
            os.makedirs(os.path.dirname(self.memory_file), exist_ok=True)
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(self.memory_data, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save memory: {e}")
    
    def get_history(self, limit: int = 10) -> list:
        """Get recent research history"""
        return self.memory_data["research_sessions"][-limit:]
    
    def get_stats(self) -> dict:
        """Get memory statistics"""
        return {
            "total_sessions": len(self.memory_data["research_sessions"]),
            "total_insights": len(self.memory_data["insights"]),
            "created": self.memory_data.get("created", "Unknown")
        }


class PlanningTool:
    """Planning tool for creating and managing research plans"""
    
    def __init__(self):
        self.name = "planning_tool"
        self.description = "Create and manage strategic research plans"
    
    def create_structured_plan(self, query: str, depth: str, plan_text: str) -> Dict[str, Any]:
        """Create a structured research plan using AI-generated plan text"""
        print(f"    Creating {depth} plan for: {query}")
        
        # Parse the AI-generated plan text to extract structured information
        plan = self._parse_ai_plan(query, depth, plan_text)
        
        return plan
    
    def _parse_ai_plan(self, query: str, depth: str, plan_text: str) -> Dict[str, Any]:
        """Parse AI-generated plan text into structured format"""
        import re
        
        # Initialize plan structure
        plan = {
            "query": query,
            "depth": depth,
            "objectives": [],
            "tasks": [],
            "recommended_subagents": [],
            "complexity": depth,
            "status": "created",
            "ai_generated_plan": plan_text
        }
        
        # Extract objectives (lines starting with "Objective:" or "Goal:")
        objectives = re.findall(r'(?:Objective|Goal):\s*(.+)', plan_text, re.IGNORECASE)
        if objectives:
            plan["objectives"] = objectives
        else:
            plan["objectives"] = [f"Conduct comprehensive research on {query}"]
        
        # Extract tasks (lines with numbers, bullets, or "Task:")
        task_patterns = [
            r'(?:Task\s*\d+|Step\s*\d+):\s*(.+)',
            r'^\d+\.\s*(.+)',
            r'^[-*•]\s*(.+)',
            r'(?:Task|Step):\s*(.+)'
        ]
        
        tasks = []
        for pattern in task_patterns:
            found_tasks = re.findall(pattern, plan_text, re.MULTILINE | re.IGNORECASE)
            tasks.extend(found_tasks)
        
        # Clean and filter tasks
        tasks = [task.strip() for task in tasks if len(task.strip()) > 10]
        
        if tasks:
            plan["tasks"] = tasks[:8]  # Limit to 8 tasks max
        else:
            # Fallback: extract sentences that look like tasks
            sentences = re.split(r'[.!?]+', plan_text)
            task_sentences = [s.strip() for s in sentences if any(word in s.lower() for word in 
                            ['analyze', 'research', 'investigate', 'examine', 'evaluate', 'assess', 'review', 'study'])]
            plan["tasks"] = task_sentences[:5] if task_sentences else [f"Research and analyze {query}"]
        
        # Extract recommended subagents
        subagent_keywords = {
            'technical': ['technical', 'technology', 'engineering', 'software', 'programming', 'development'],
            'scientific': ['scientific', 'research', 'study', 'analysis', 'data', 'evidence'],
            'business': ['business', 'market', 'commercial', 'economic', 'financial', 'strategy'],
            'medical': ['medical', 'health', 'healthcare', 'clinical', 'treatment', 'therapy'],
            'legal': ['legal', 'law', 'regulation', 'compliance', 'policy', 'regulatory'],
            'environmental': ['environmental', 'climate', 'sustainability', 'green', 'ecological'],
            'social': ['social', 'community', 'cultural', 'society', 'behavioral', 'psychological'],
            'financial': ['financial', 'investment', 'funding', 'cost', 'budget', 'economic']
        }
        
        # Analyze query and plan text to determine relevant subagents
        text_to_analyze = (query + " " + plan_text).lower()
        recommended_subagents = []
        
        for subagent, keywords in subagent_keywords.items():
            if any(keyword in text_to_analyze for keyword in keywords):
                recommended_subagents.append(subagent)
        
        # Ensure we have at least one subagent and limit based on depth
        if not recommended_subagents:
            recommended_subagents = ['technical', 'scientific']
        
        # Limit subagents based on depth
        if depth == "standard":
            plan["recommended_subagents"] = recommended_subagents[:1]
        elif depth == "thorough":
            plan["recommended_subagents"] = recommended_subagents[:2]
        else:  # comprehensive
            plan["recommended_subagents"] = recommended_subagents[:3]
        
        return plan
    
    def update_plan_status(self, plan: Dict[str, Any], status: str) -> str:
        """Update plan status"""
        plan["status"] = status
        plan["updated"] = datetime.now().isoformat()
        
        print(f"    Plan status updated to: {status}")
        return f"Plan status updated to: {status}"