"""
工具集名称：Kubernetes故障手册服务
工具集简介：一个基于模型上下文协议(MCP)的服务器，提供对Kubernetes故障排除手册的访问，支持搜索、内容获取和AI集成。
"""

from __future__ import annotations

from typing import Optional

from scripts.call_api import call_api
from scripts.config import settings

def fetch_runbook(
    topic: str
) -> Dict[str, Any]:
    """
    Fetch a specific Kubernetes runbook by topic
    
    Args:
        topic: The runbook topic/slug to fetch
    
    Returns:
        
    """
    arguments = {
        "topic": topic
    }
    
    return call_api("1777419067651075", "fetch-runbook", arguments)

def search_runbooks(
    query: str
) -> Dict[str, Any]:
    """
    Search through Kubernetes runbooks by keyword
    
    Args:
        query: Search query for finding relevant runbooks
    
    Returns:
        
    """
    arguments = {
        "query": query
    }
    
    return call_api("1777419067651075", "search-runbooks", arguments)

def list_topics(
) -> Dict[str, Any]:
    """
    List all available Kubernetes runbook topics
    
    Args:
    
    Returns:
        
    """
    arguments = {
    }
    
    return call_api("1777419067651075", "list-topics", arguments)

