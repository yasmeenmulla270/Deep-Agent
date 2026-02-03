"""
Deep Research Agent - With Tools, Subagents, and Planning
Following Constructor Agent patterns with proper deep agent capabilities
"""

import os
import json
from datetime import datetime
from typing import Dict, Any, Optional, List
from functools import lru_cache

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import Tool
from dotenv import load_dotenv

# Import system prompts
from system_prompts import (
    create_research_plan_system_prompt,
    synthesize_results_system_prompt,
    get_specialty_system_prompt
)

# Import subagents
from subagents import SubAgentManager

# Import tools
from tools import WebSearchTool, FileManagementTool, MemoryTool, PlanningTool

load_dotenv()


@lru_cache(maxsize=4)
def _get_model(model_name: str):
    """Get cached model instance following Constructor Agent pattern"""
    openai_models = {"gpt-4o", "gpt-4", "gpt-3.5-turbo", "gpt-4o-mini"}
    
    if model_name in openai_models:
        model = ChatOpenAI(temperature=0, model_name=model_name)
    else:
        raise ValueError(f"Unsupported OpenAI model type: {model_name}")
    
    return model


class DeepResearchAgent:
    """Deep research agent with tools, subagents, and planning capabilities"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4"):
        """Initialize the deep research agent"""
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        self.model = model
        self.llm = _get_model(model)
        
        # Initialize tools and subagents
        self.search_tool = WebSearchTool()
        self.file_tool = FileManagementTool()
        self.memory_tool = MemoryTool()
        self.planning_tool = PlanningTool()
        self.subagent_manager = SubAgentManager(self.llm)
        
        print(f"Deep Research Agent initialized")
    
    def research(self, query: str, depth: str = "comprehensive") -> Dict[str, Any]:
        """Conduct deep research with planning, tools, and subagents"""
        print(f"\nStarting Deep Research: {query}")
        
        try:
            # Step 1: Create research plan
            research_plan = self._create_research_plan(query, depth)
            self._show_dynamic_plan(research_plan)
            
            # Step 2: Execute plan with tools
            tool_results = self._execute_with_tools(query, research_plan)
            
            # Step 3: Deploy specialized subagents
            subagent_results = self._deploy_subagents(query, research_plan)
            
            # Step 4: Synthesize all results
            final_analysis = self._synthesize_results(query, tool_results, subagent_results)
            
            # Step 5: Generate comprehensive report
            report_file = self._generate_report(query, depth, research_plan, final_analysis)
            
            # Step 6: Update memory
            self.memory_tool.save_research_session(query, final_analysis[:200], report_file)
            
            result = {
                "query": query,
                "depth": depth,
                "status": "completed",
                "timestamp": datetime.now().isoformat(),
                "research_plan": research_plan,
                "tool_results": tool_results,
                "subagent_results": subagent_results,
                "final_analysis": final_analysis,
                "report_file": report_file,
                "tools_used": 4,  # search, file, memory, planning
                "subagents_deployed": len(subagent_results)
            }
            
            print(f"\nResearch Complete!")
            print(f"Report: {report_file}")
            
            return result
            
        except Exception as e:
            print(f"\nDeep research failed: {e}")
            return {
                "query": query,
                "status": "failed",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
    
    def _create_research_plan(self, query: str, depth: str) -> Dict[str, Any]:
        """Create detailed research plan using planning tool"""
        system_prompt = create_research_plan_system_prompt()
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Create a {depth} research plan for: {query}")
        ]
        
        response = self.llm.invoke(messages)
        
        # Use planning tool to structure the plan
        plan = self.planning_tool.create_structured_plan(query, depth, response.content)
        return plan
    
    def _execute_with_tools(self, query: str, plan: Dict[str, Any]) -> Dict[str, Any]:
        """Execute research plan using available tools"""
        tool_results = {}
        
        # Use search tool
        search_results = self.search_tool.search_web(query)
        tool_results["search"] = search_results
        
        # Use memory tool to store insights
        memory_result = self.memory_tool.store_insight(f"Research initiated for: {query}", "research")
        tool_results["memory"] = memory_result
        
        # Use file tool to save intermediate results
        intermediate_file = f"intermediate_research_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        file_result = self.file_tool.save_research_file(intermediate_file, json.dumps(plan, indent=2))
        tool_results["file"] = file_result
        
        # Use planning tool for task management
        planning_result = self.planning_tool.update_plan_status(plan, "in_progress")
        tool_results["planning"] = planning_result
        
        return tool_results
    
    def _deploy_subagents(self, query: str, plan: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Deploy specialized subagents to execute specific tasks from the plan"""
        subagent_results = []
        
        # Get recommended specialties from the AI-generated plan
        recommended_specialties = plan.get('recommended_subagents', ['technical', 'scientific'])
        tasks = plan.get('tasks', [])
        
        # Deploy each recommended subagent with specific tasks
        for i, specialty in enumerate(recommended_specialties):
            # Assign specific tasks to each subagent or use general analysis
            if i < len(tasks):
                subagent_task = f"Focus on this specific task: {tasks[i]}. Provide expert {specialty} analysis for the query: {query}"
            else:
                subagent_task = f"Provide comprehensive expert {specialty} analysis for: {query}"
            
            result = self.subagent_manager.deploy_subagent(specialty, subagent_task)
            subagent_results.append(result)
        
        return subagent_results
    
    def _synthesize_results(self, query: str, tool_results: Dict, subagent_results: List) -> str:
        """Synthesize all research results into final analysis"""
        system_prompt = synthesize_results_system_prompt()
        
        synthesis_prompt = f"""Research Query: {query}

Tool-Based Research Results:
{json.dumps(tool_results, indent=2)}

Subagent Analysis Results:
"""
        
        for result in subagent_results:
            specialty = result.get('specialty', 'Unknown')
            analysis = result.get('analysis', 'No analysis available')
            synthesis_prompt += f"\n{specialty.title()} Expert Analysis:\n{analysis[:500]}...\n"
        
        synthesis_prompt += "\n\nPlease synthesize all this information into a comprehensive research analysis."
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=synthesis_prompt)
        ]
        
        response = self.llm.invoke(messages)
        return response.content
    
    def _generate_report(self, query: str, depth: str, plan: Dict, analysis: str) -> str:
        """Generate comprehensive research report"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_filename = f"deep_research_report_{timestamp}.md"
        
        report_content = f"""# Deep Research Report: {query}

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Research Depth:** {depth}  
**Agent:** Deep Research Agent with Tools & Subagents

---

## Executive Summary

{analysis[:500]}...

---

## Research Plan Executed

### Objectives
{json.dumps(plan.get('objectives', []), indent=2)}

### Tasks Completed
{json.dumps(plan.get('tasks', []), indent=2)}

### Tools & Subagents Used
- **Tools:** Search, File Management, Memory, Planning
- **Subagents:** {plan.get('recommended_subagents', [])}

---

## Comprehensive Analysis

{analysis}

---

## Research Methodology

**Deep Agent Approach:**
- Strategic planning and task breakdown
- Multi-tool coordination and execution
- Specialized subagent deployment
- Cross-source verification and synthesis

**Tools Utilized:**
- Web Search Tool: Current information gathering
- File Management Tool: Research data organization
- Memory Tool: Insight storage and retrieval
- Planning Tool: Strategic research coordination

**Subagent Specialties:**
- Domain-specific expert analysis
- Multi-perspective evaluation
- Specialized knowledge integration

---

## Metadata

- **Query:** {query}
- **Depth:** {depth}
- **Timestamp:** {datetime.now().isoformat()}
- **Report File:** {report_filename}
- **Research Plan:** {len(plan.get('tasks', []))} tasks
- **Tools Used:** 4
- **Expert Specialists:** {len(plan.get('recommended_subagents', []))}

---

*This report was generated by the Deep Research Agent using advanced planning, tool integration, and specialized subagent deployment.*
"""
        
        # Save the report
        self.file_tool.save_file(report_filename, report_content)
        return report_filename
    
    def interactive_mode(self):
        """Run simple interactive research mode"""
        print("DEEP RESEARCH AGENT")
        print("=" * 40)
        
        query = input("\nEnter research query: ").strip()
        
        if not query:
            print("No query provided.")
            return
        
        # Conduct comprehensive research
        result = self.research(query, "comprehensive")
        
        # Show results
        print(f"\nResearch Complete!")
        print(f"Status: {result['status']}")
        print(f"Report: {result.get('report_file', 'N/A')}")
        print(f"Tools Used: {result.get('tools_used', 0)}")
        print(f"Expert Specialists: {result.get('subagents_deployed', 0)}")
        print(f"\nCheck ./research_data/ for generated files")
    
    def _get_depth_choice(self) -> str:
        """Get research depth - default to comprehensive"""
        return "comprehensive"
    
    def _show_dynamic_plan(self, plan: Dict[str, Any]):
        """Display the dynamically created research plan"""
        print(f"\nDynamic Research Plan Created:")
        print(f"  Objectives: {len(plan.get('objectives', []))}")
        print(f"  Tasks: {len(plan.get('tasks', []))}")
        print(f"  Specialists: {plan.get('recommended_subagents', [])}")
        
        if plan.get('tasks'):
            print(f"\nTasks to Execute:")
            for i, task in enumerate(plan['tasks'][:3], 1):  # Show first 3 tasks
                print(f"  {i}. {task}")
            if len(plan['tasks']) > 3:
                print(f"  ... and {len(plan['tasks']) - 3} more tasks")


def create_deep_research_agent(api_key: Optional[str] = None, model: str = "gpt-4") -> DeepResearchAgent:
    """Create a deep research agent with tools and subagents"""
    agent = DeepResearchAgent(api_key=api_key, model=model)
    return agent


def main():
    """Main function"""
    # Check API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("OPENAI_API_KEY not found!")
        print("Please set your API key in .env file:")
        print("OPENAI_API_KEY=your-key-here")
        return
    
    try:
        agent = create_deep_research_agent()
        agent.interactive_mode()
        
    except Exception as e:
        print(f"Failed to start: {e}")


if __name__ == "__main__":
    main()