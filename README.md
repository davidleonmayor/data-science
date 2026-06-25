# Project 01: Chat Application

This project implements a full-featured chat interface using OpenAI API that:
- Maintains conversation history with get_set methods
- Stores conversation data in a persistent list
- Provides interactive chat loop with user input
- Supports history viewing to see the complete conversation chain
- Includes command options: quit/exit to finish, history to view past messages

Features:
- Interactive chat interface with real-time API responses
- Complete conversation history tracking
- Formatted message display with role identification
- Graceful exit handling with confirmation
- Simple command interface for navigation

Usage:
    make start - Launch the interactive chat
    make help   - Show available commands

## File Structure:

```
/data-science/
├── main.py           # Core chat interface
├── Makefile          # Build and execution commands
└── requirements.txt  # Project dependencies
```