# nodes/__init__.py

# Up-importing functions so they can be accessed directly from 'nodes'
from .agents import scientist_node, philosopher_node
from .memory import memory_node
from .judge import judge_node
from .coordinator import router_logic
from .user_input import user_input_node
# This defines what is exported when someone uses 'from nodes import *'
__all__ = [
    "scientist_node",
    "philosopher_node",
    "memory_node",
    "judge_node",
    "router_logic",
    "user_input_node"
]