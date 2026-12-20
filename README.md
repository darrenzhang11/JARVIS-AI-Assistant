# J.A.R.V.I.S. — AI-Powered Personal Assistant

A voice-controlled artificial intelligence assistant built with Python, integrating conversational AI, real-time internet search, business analytics, persistent memory, and desktop automation through a futuristic graphical interface.

## Project Overview

Inspired by JARVIS from Iron Man, this project explores how artificial intelligence can be integrated with everyday computer operations, business intelligence, and personal productivity.  

## Application Preview

![JARVIS Desktop Interface](assets/jarvis-dashboard.png)

## Key Features

- **Conversational AI:** Real-time voice interaction powered by ElevenLabs.
- **Live Internet Search:** Access to online information through the Tavily API.
- **Business Analytics:** Revenue, profit, profit margin, and performance analysis using Pandas.
- **Persistent Memory:** Stores and retrieves information across sessions using JSON.
- **Computer Automation:** Opens applications and websites through voice commands.
- **System Diagnostics:** Monitors CPU, RAM, disk usage, and battery levels.
- **System Controls:** Supports screenshots, volume adjustments, and computer locking.
- **Desktop Interface:** Animated AI reactor, live system metrics, conversation logs, and session controls.
- **Conversation Logging:** Maintains timestamped conversation records locally.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| ElevenLabs | Conversational voice AI |
| Tavily API | Real-time internet search |
| Pandas | Business and financial analytics |
| CustomTkinter | Graphical user interface |
| Psutil | System performance monitoring |
| PyAutoGUI | Desktop automation |
| JSON | Persistent memory storage |
| Python-dotenv | Environment variable management |

## Project Architecture

| File | Function |
|---|---|
| main.py | Core AI assistant and tool integration |
| jarvis_gui.py | Interactive desktop dashboard |
| analytics.py | Business analytics engine |
| web_search.py | Internet search integration |
| memory.py | Persistent memory management |
| computer_control.py | Application and website automation |
| system_control.py | System diagnostics and controls |
| sales_data.csv | Sample business dataset |
| requirements.txt | Project dependencies |

## Installation

1. Clone or download the repository.
2. Create a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and configure your own API credentials.
5. Configure an ElevenLabs conversational agent with the corresponding client tools.
6. Launch the desktop application using `python jarvis_gui.py`.

The application is designed for Windows. ElevenLabs and Tavily accounts are required for their respective services.

## Example Voice Commands

- "JARVIS, run a system diagnostic."
- "JARVIS, analyze the business performance."
- "JARVIS, search the internet for the latest technology news."
- "JARVIS, remember that my favorite baseball team is the Atlanta Braves."
- "JARVIS, open LinkedIn."
- "JARVIS, take a screenshot."
- "JARVIS, increase my volume."
- "JARVIS, shut down."

## Skills Demonstrated

Python development, API integration, artificial intelligence, business intelligence, data analytics, object-oriented programming, automation, error handling, and graphical interface development.

## Future Enhancements

- Advanced document analysis
- Calendar and email integration
- Enhanced contextual memory
- Speech-responsive visual animations
- Expanded business analytics capabilities

## Author

**Darren Zhang**

Management Information Systems | University of Georgia

Developed as an independent project exploring the intersection of artificial intelligence, business analytics, and technology automation.
