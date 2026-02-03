"""
Streamlit UI for Deep Research Agent
Clean and user-friendly interface
"""

import streamlit as st
import os
from datetime import datetime
import json
from deep_agent import create_deep_research_agent
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Deep Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .research-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .status-success {
        color: #28a745;
        font-weight: bold;
    }
    .status-error {
        color: #dc3545;
        font-weight: bold;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'agent' not in st.session_state:
        st.session_state.agent = None
    if 'research_history' not in st.session_state:
        st.session_state.research_history = []
    if 'current_research' not in st.session_state:
        st.session_state.current_research = None

def check_api_key():
    """Check if OpenAI API key is available"""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        st.error("⚠️ OpenAI API Key not found!")
        st.info("Please set your OPENAI_API_KEY in the .env file")
        st.code("OPENAI_API_KEY=your-key-here")
        return False
    return True

def create_agent():
    """Create the research agent"""
    try:
        if st.session_state.agent is None:
            with st.spinner("Initializing Deep Research Agent..."):
                st.session_state.agent = create_deep_research_agent()
        return True
    except Exception as e:
        st.error(f"Failed to initialize agent: {e}")
        return False

def main():
    """Main Streamlit application"""
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🔬 Deep Research Agent</h1>', unsafe_allow_html=True)
    st.markdown("**AI-Powered Research with Tools & Expert Specialists**")
    
    # Sidebar
    with st.sidebar:
        st.header("🛠️ Agent Status")
        
        # API Key Check
        if check_api_key():
            st.success("✅ API Key Found")
            
            # Agent Initialization
            if create_agent():
                st.success("✅ Agent Ready")
                
                # Agent Info
                st.subheader("🤖 Capabilities")
                st.write("• Strategic Research Planning")
                st.write("• Multi-Tool Coordination")
                st.write("• Expert Specialist Consultation")
                st.write("• Comprehensive Report Generation")
                
                # Memory Stats
                if st.session_state.agent:
                    try:
                        stats = st.session_state.agent.memory_tool.get_stats()
                        st.subheader("📊 Memory Stats")
                        st.metric("Research Sessions", stats.get('total_sessions', 0))
                        st.metric("Stored Insights", stats.get('total_insights', 0))
                    except:
                        pass
            else:
                st.error("❌ Agent Failed")
        else:
            st.error("❌ API Key Missing")
    
    # Main Content
    if not check_api_key() or not st.session_state.agent:
        st.warning("Please configure your API key to continue.")
        return
    
    # Research Interface
    st.header("🔍 Start New Research")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        research_query = st.text_input(
            "What would you like to research?",
            placeholder="e.g., AI in healthcare, blockchain technology, climate change solutions...",
            help="Enter your research topic or question"
        )
    
    with col2:
        research_depth = st.selectbox(
            "Research Depth",
            ["comprehensive", "thorough", "standard"],
            index=0,
            help="Choose the depth of research analysis"
        )
    
    # Research Button
    if st.button("🚀 Start Research", type="primary", use_container_width=True):
        if research_query.strip():
            conduct_research(research_query.strip(), research_depth)
        else:
            st.warning("Please enter a research query.")
    
    # Display Current Research
    if st.session_state.current_research:
        display_research_results(st.session_state.current_research)
    
    # Research History
    display_research_history()

def conduct_research(query: str, depth: str):
    """Conduct research and display results"""
    st.header("🔬 Research in Progress")
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Update progress
        status_text.text("🎯 Creating research plan...")
        progress_bar.progress(20)
        
        # Conduct research
        with st.spinner("Conducting deep research..."):
            result = st.session_state.agent.research(query, depth)
        
        # Update progress
        progress_bar.progress(100)
        status_text.text("✅ Research completed!")
        
        # Store result
        st.session_state.current_research = result
        st.session_state.research_history.append(result)
        
        # Success message
        st.success(f"Research completed successfully! Generated report: {result.get('report_file', 'N/A')}")
        
    except Exception as e:
        st.error(f"Research failed: {e}")
        progress_bar.progress(0)
        status_text.text("❌ Research failed")

def display_research_results(result: dict):
    """Display research results"""
    st.header("📋 Research Results")
    
    # Basic Info
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Status", result.get('status', 'Unknown').title())
    
    with col2:
        st.metric("Tools Used", result.get('tools_used', 0))
    
    with col3:
        st.metric("Expert Specialists", result.get('subagents_deployed', 0))
    
    with col4:
        st.metric("Research Depth", result.get('depth', 'Unknown').title())
    
    # Research Plan
    if result.get('research_plan'):
        st.subheader("📝 Research Plan Executed")
        plan = result['research_plan']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Objectives:**")
            objectives = plan.get('objectives', [])
            for i, obj in enumerate(objectives[:3], 1):
                st.write(f"{i}. {obj}")
        
        with col2:
            st.write("**Expert Specialists:**")
            specialists = plan.get('recommended_subagents', [])
            for specialist in specialists:
                st.write(f"• {specialist.title()} Expert")
    
    # Final Analysis Preview
    if result.get('final_analysis'):
        st.subheader("🎯 Key Findings")
        analysis = result['final_analysis']
        # Show first 500 characters
        preview = analysis[:500] + "..." if len(analysis) > 500 else analysis
        st.write(preview)
        
        # Expandable full analysis
        with st.expander("View Full Analysis"):
            st.write(analysis)
    
    # Files Generated
    st.subheader("📁 Generated Files")
    if result.get('report_file'):
        st.write(f"📄 **Research Report:** `{result['report_file']}`")
        
        # Download button for report
        try:
            with open(result['report_file'], 'r', encoding='utf-8') as f:
                report_content = f.read()
            
            st.download_button(
                label="📥 Download Report",
                data=report_content,
                file_name=result['report_file'],
                mime="text/markdown"
            )
        except:
            st.write("Report file not accessible for download")

def display_research_history():
    """Display research history"""
    if not st.session_state.research_history:
        return
    
    st.header("📚 Research History")
    
    # Show recent research sessions
    for i, research in enumerate(reversed(st.session_state.research_history[-5:]), 1):
        with st.expander(f"Research {i}: {research.get('query', 'Unknown Query')}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Status:** {research.get('status', 'Unknown')}")
                st.write(f"**Depth:** {research.get('depth', 'Unknown')}")
                st.write(f"**Tools Used:** {research.get('tools_used', 0)}")
            
            with col2:
                st.write(f"**Specialists:** {research.get('subagents_deployed', 0)}")
                st.write(f"**Report:** {research.get('report_file', 'N/A')}")
                timestamp = research.get('timestamp', '')
                if timestamp:
                    st.write(f"**Time:** {timestamp[:19].replace('T', ' ')}")

# Additional Features
def show_agent_commands():
    """Show available agent commands"""
    st.sidebar.subheader("💡 Quick Actions")
    
    if st.sidebar.button("📊 Memory Stats"):
        if st.session_state.agent:
            stats = st.session_state.agent.memory_tool.get_stats()
            st.sidebar.json(stats)
    
    if st.sidebar.button("📜 Research History"):
        if st.session_state.agent:
            history = st.session_state.agent.memory_tool.get_history(5)
            for i, session in enumerate(history, 1):
                st.sidebar.write(f"{i}. {session.get('query', 'Unknown')}")

if __name__ == "__main__":
    main()