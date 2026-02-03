"""
Subagents for Deep Research Agent
Specialized subagents for domain expertise
"""

from datetime import datetime
from typing import Dict, Any
from langchain_core.messages import HumanMessage, SystemMessage
from system_prompts import get_specialty_system_prompt


class SubAgentManager:
    """Manager for specialized subagents"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialties = [
            "technical", "scientific", "business", "medical",
            "legal", "environmental", "social", "financial"
        ]
    
    def deploy_subagent(self, specialty: str, task: str) -> Dict[str, Any]:
        """Deploy a specialized subagent"""
        if specialty not in self.specialties:
            return {
                "specialty": specialty,
                "status": "error",
                "error": f"Unknown specialty: {specialty}"
            }
        
        try:
            system_prompt = get_specialty_system_prompt(specialty)
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=f"Provide {specialty} expert analysis for: {task}")
            ]
            
            response = self.llm.invoke(messages)
            
            return {
                "specialty": specialty,
                "task": task,
                "status": "completed",
                "analysis": response.content,
                "summary": response.content[:300] + "..." if len(response.content) > 300 else response.content,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "specialty": specialty,
                "task": task,
                "status": "error",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }


class TechnicalSubAgent:
    """Technical research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "technical"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide technical analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide technical expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }


class ScientificSubAgent:
    """Scientific research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "scientific"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide scientific analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide scientific expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }


class BusinessSubAgent:
    """Business research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "business"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide business analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide business expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }


class MedicalSubAgent:
    """Medical research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "medical"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide medical analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide medical expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }


class LegalSubAgent:
    """Legal research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "legal"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide legal analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide legal expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }


class EnvironmentalSubAgent:
    """Environmental research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "environmental"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide environmental analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide environmental expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }


class SocialSubAgent:
    """Social research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "social"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide social analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide social expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }


class FinancialSubAgent:
    """Financial research specialist subagent"""
    
    def __init__(self, llm):
        self.llm = llm
        self.specialty = "financial"
    
    def analyze(self, task: str) -> Dict[str, Any]:
        """Provide financial analysis"""
        system_prompt = get_specialty_system_prompt(self.specialty)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Provide financial expert analysis for: {task}")
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "specialty": self.specialty,
            "task": task,
            "status": "completed",
            "analysis": response.content,
            "timestamp": datetime.now().isoformat()
        }