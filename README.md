# 🔬 Deep Research Agent

An AI-powered research assistant that combines strategic planning, multi-tool coordination, and specialized expert analysis to conduct comprehensive research on any topic.

## ✨ Features

🧠 **Intelligent Planning**: Creates dynamic, tailored research plans for each query
🛠️ **Multi-Tool Coordination**: Web search, file management, memory system, and strategic planning
👥 **Expert Specialists**: 8 domain experts (Technical, Scientific, Business, Medical, Legal, Environmental, Social, Financial)
📊 **Beautiful UI**: Clean Streamlit interface with real-time progress tracking
📝 **Comprehensive Reports**: Detailed markdown reports with key findings and analysis
🧠 **Learning Memory**: Persistent memory system that improves over time

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/yasmeenmulla270/Deep-Agent.git
cd Deep-Agent
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment
Create `.env` file:
```
OPENAI_API_KEY=your-openai-api-key-here
```

### 4. Run the Agent

**Option A: Streamlit UI (Recommended)**
```bash
streamlit run streamlit_app.py
```
Then open: http://localhost:8501

**Option B: Command Line**
```bash
python deep_agent.py
```

**Option C: Demo Script**
```bash
python demo_agent.py
```

## 🎯 How It Works

1. **Strategic Planning**: Agent analyzes your query and creates a detailed research plan
2. **Tool Execution**: Uses web search, file management, memory, and planning tools
3. **Expert Analysis**: Deploys relevant specialist subagents for domain expertise
4. **Synthesis**: Combines all findings into comprehensive analysis
5. **Report Generation**: Creates detailed markdown reports
6. **Memory Storage**: Saves research for future reference and learning

## 🛠️ Architecture

```
Deep Research Agent
├── 🧠 Core Agent (deep_agent.py)
├── 🔧 Tools System (tools.py)
│   ├── Web Search Tool
│   ├── File Management Tool
│   ├── Memory Tool
│   └── Planning Tool
├── 👥 Subagents (subagents.py)
│   ├── Technical Expert
│   ├── Scientific Expert
│   ├── Business Expert
│   ├── Medical Expert
│   ├── Legal Expert
│   ├── Environmental Expert
│   ├── Social Expert
│   └── Financial Expert
├── 📝 System Prompts (system_prompts.py)
└── 🖥️ Streamlit UI (streamlit_app.py)
```

## 📊 Example Research Process

**Query**: "AI in healthcare"

**Research Plan Created**:
- Objectives: Analyze AI applications, evaluate benefits/risks, assess market potential
- Tasks: Literature review, technology analysis, regulatory assessment, market research
- Specialists: Technical Expert, Medical Expert, Business Expert

**Tools Executed**:
- Web search for current information
- File management for data organization
- Memory system for insight storage
- Planning tool for coordination

**Expert Analysis**:
- Technical Expert: AI algorithms, implementation challenges
- Medical Expert: Clinical applications, safety considerations
- Business Expert: Market opportunities, ROI analysis

**Final Output**:
- Comprehensive research report
- Key findings and recommendations
- Multi-perspective analysis
- Actionable insights

## 🎨 Streamlit UI Features

- **Clean Interface**: Professional, user-friendly design
- **Real-time Progress**: Live updates during research process
- **Interactive Results**: Expandable sections, downloadable reports
- **Research History**: Track and revisit past research
- **Agent Status**: Monitor tools, specialists, and memory stats

## 📁 File Structure

```
├── deep_agent.py              # Core research agent
├── tools.py                   # Research tools
├── subagents.py              # Specialist subagents
├── system_prompts.py         # AI system prompts
├── streamlit_app.py          # Streamlit UI
├── demo_agent.py             # Demo script
├── requirements.txt          # Dependencies
├── .env                      # Environment variables
├── .gitignore               # Git ignore rules
└── research_data/           # Generated research files
    ├── deep_memory.json     # Agent memory
    └── reports/             # Research reports
```

## 🔧 Configuration

### Environment Variables
```bash
OPENAI_API_KEY=your-openai-api-key    # Required
MODEL_NAME=gpt-4                      # Optional (default: gpt-4)
```

### Customization
- **Add New Specialists**: Edit `subagents.py` to add domain experts
- **Modify Tools**: Extend `tools.py` with new capabilities
- **Custom Prompts**: Update `system_prompts.py` for specialized behavior
- **UI Customization**: Modify `streamlit_app.py` for interface changes

## 📈 Use Cases

- **Market Research**: Comprehensive market analysis and competitive intelligence
- **Academic Research**: Literature reviews and multi-disciplinary analysis
- **Business Analysis**: Strategic planning and opportunity assessment
- **Technology Evaluation**: Technical feasibility and implementation planning
- **Policy Research**: Regulatory analysis and compliance assessment

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/) and [OpenAI](https://openai.com/)
- UI powered by [Streamlit](https://streamlit.io/)
- Inspired by the need for intelligent, multi-perspective research

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yasmeenmulla270/Deep-Agent/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yasmeenmulla270/Deep-Agent/discussions)
- **Email**: [Your Email]

---

**Built with ❤️ for researchers, analysts, and curious minds everywhere!**