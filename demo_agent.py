

import os
from dotenv import load_dotenv
from deep_agent import create_deep_research_agent

load_dotenv()


def run_deep_research_demo():
    """Run interactive deep research demonstration"""
    print("DEEP RESEARCH AGENT - LIVE DEMONSTRATION")
    print("=" * 60)
    
    # Check API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("Please set OPENAI_API_KEY in .env file")
        return
    
    try:
        # Create deep research agent
        print("\nINITIALIZING DEEP RESEARCH AGENT...")
        agent = create_deep_research_agent()
        
        # Get research query from user
        print("\n" + "=" * 60)
        print("ENTER YOUR RESEARCH QUERY")
        print("=" * 60)
        
        query = input("\nWhat would you like to research? ").strip()
        
        if not query:
            print("No query provided. Using default query for demo.")
            query = "Latest developments in renewable energy"
        
        # Get research depth from user
        # print("\nSELECT RESEARCH DEPTH:")
        # print("1. Standard (basic planning + tools)")
        # print("2. Thorough (enhanced planning + tools + 2 subagents)")
        # print("3. Comprehensive (full planning + tools + 3 subagents)")
        
        depth_choice = input("\nChoose (1-3, Enter for comprehensive): ").strip()
        # depth_map = {"1": "standard", "2": "thorough", "3": "comprehensive"}
        depth = depth_map.get(depth_choice, "comprehensive")
        
        print(f"\n" + "=" * 60)
        print(f"RESEARCH CONFIGURATION")
        print(f"=" * 60)
        print(f"Query: {query}")
        print(f"Depth: {depth}")
        print(f"Starting deep research workflow...")
        
        # Conduct deep research
        result = agent.research(query, depth)
        
        # Show comprehensive results
        print(f"\n" + "=" * 60)
        print(f"DEEP RESEARCH COMPLETED!")
        print(f"=" * 60)
        
        print(f"\nRESEARCH RESULTS:")
        print(f"   Status: {result['status']}")
        print(f"   Query: {result['query']}")
        print(f"   Depth: {result['depth']}")
        print(f"   Report File: {result.get('report_file', 'N/A')}")
        print(f"   Tools Used: {result.get('tools_used', 0)}")
        print(f"   Expert Specialists: {result.get('subagents_deployed', 0)}")
        
        if result.get('research_plan'):
            plan = result['research_plan']
            print(f"\nRESEARCH PLAN EXECUTED:")
            print(f"   Objectives: {len(plan.get('objectives', []))}")
            print(f"   Tasks Completed: {len(plan.get('tasks', []))}")
            print(f"   Recommended Subagents: {plan.get('recommended_subagents', [])}")
            print(f"   Estimated Duration: {plan.get('estimated_duration', 'N/A')}")
        
        if result.get('tool_results'):
            print(f"\nTOOLS EXECUTED:")
            for tool_name, tool_result in result['tool_results'].items():
                print(f"   {tool_name.title()} Tool: Working")
        
        if result.get('subagent_results'):
            print(f"\nEXPERT SPECIALISTS CONSULTED:")
            for subagent in result['subagent_results']:
                specialty = subagent.get('specialty', 'Unknown')
                status = subagent.get('status', 'Unknown')
                print(f"   {specialty.title()} Expert: {status}")
        
        print(f"\nFILES CREATED:")
        print(f"   Research Report: {result.get('report_file', 'N/A')}")
        print(f"   Memory Updated: deep_memory.json")
        print(f"   Intermediate Files: Created during execution")
        
        # print(f"\nDEEP AGENT CAPABILITIES DEMONSTRATED:")
        # print(f"   Strategic Planning & Task Breakdown")
        # print(f"   Multi-Tool Coordination & Execution")
        # print(f"   Specialized Subagent Deployment")
        # print(f"   Cross-Source Analysis & Synthesis")
        # print(f"   Comprehensive Report Generation")
        # print(f"   Memory Management & Knowledge Storage")
        
        return result
        
    except Exception as e:
        print(f"Demo failed: {e}")
        import traceback
        traceback.print_exc()
        return None


def run_simple_research():
    """Run simple single-query research"""
    print("DEEP RESEARCH AGENT")
    print("=" * 40)
    
    # Check API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("Please set OPENAI_API_KEY in .env file")
        return
    
    try:
        # Create deep research agent
        agent = create_deep_research_agent()
        
        # Get research query from user
        query = input("\nEnter your research query: ").strip()
        
        if not query:
            print("No query provided.")
            return
        
        # Conduct comprehensive research
        result = agent.research(query, "comprehensive")
        
        # Show results
        print(f"\nResearch Complete!")
        print(f"Status: {result['status']}")
        print(f"Report: {result.get('report_file', 'N/A')}")
        
    except Exception as e:
        print(f"Research failed: {e}")


if __name__ == "__main__":
    # Run simple single-query research
    run_simple_research()