# ATG Technical Assignment — Multi-Agent Debate DAG (LangGraph)

##  Objective
This project implements a structured AI debate system using **LangGraph**. It simulates a professional debate between a **Scientist** and a **Philosopher** across exactly 8 rounds, concluding with a reasoned judgment.

## System Architecture
The workflow is designed as a cyclic Directed Acyclic Graph (DAG) that manages state transitions between agents, memory updates, and validation nodes.



### Key Components:
* **UserInputNode**: Captures and validates the debate topic via CLI.
* **AgentNodes (Scientist & Philosopher)**: Generates arguments based on profession-specific personas.
* **MemoryNode**: Slices the conversation history to provide only relevant context to the next speaker, preventing state bloat.
* **CoordinatorNode**: A routing layer that enforces the 8-round limit and ensures turn-order integrity.
* **JudgeNode**: Aggregates the full transcript to declare a winner with logical justification.
* **LoggerNode**: Persists every state transition and node message into a JSON-formatted log file.

---

##  Getting Started

### 1. Installation
Clone the repository and install the required dependencies:
```bash
pip install langgraph langchain_groq python-dotenv
```

### 2. Environment Configuration
Create a .env file in the root directory and add your Groq API Key:
```bash
GROQ_API_KEY=your_gsk_api_key_here
```

### 3. Running the Debate
Launch the system through the CLI:
```bash
python run_debate.py
```

### 🛠️ Implementation Details
Round Control & Logic
The system uses a Conditional Router to track the rounds counter in the DebateState.

Rounds 1–8: Alternates between Agent A and Agent B.

Round 9: Routes to the JudgeNode for final verdict.

Memory Slicing
To satisfy the requirement of "relevant memory only," each agent is provided with a memory_slice containing the opponent's previous statement rather than the full transcript.

Logging
Every internal state change is appended to a log file (e.g., debate_log_20251226.json) with high-fidelity timestamps, node inputs, and outputs.

### 📂 Project Structure
```bash
atg_debate/
├── nodes/                  # Node definitions
│   ├── __init__.py         # Package exports
│   ├── agents.py           # LLM logic for debaters
│   ├── coordinator.py      # Routing logic
│   ├── memory.py           # Memory management
│   ├── user_input.py       # CLI input handling
│   └── judge.py            # Final verdict logic
├── utils/                  # Helper functions
│   ├── logger.py           # Persistent logging
│   └── validation.py       # Repetition & topic checks
├── personas/               # System prompt templates
├── run_debate.py           # Main execution script
├── debate_graph.py         # LangGraph construction
└── .env                    # Configuration
```
