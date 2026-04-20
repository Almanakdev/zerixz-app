# Zerixs: Autonomous Financial Agent Network

Zerixs is a goal-based autonomous financial agent network built on **Stellar**. 

## Concept
A user sets a financial goal, capital, and risk level. Zerixs then coordinates a network of specialist AI agents that buy intelligence via **x402 microtransactions** on Stellar testnet to return a strategy.

## Project Structure
- `orchestrator.py`: Manages the x402 payment flow and agent coordination.
- `/agents`: Specialized intelligence service templates.
- `app.py`: Flask API to trigger the agent economy.

## Setup
1. Install requirements: `pip install flask`
2. Run the demo: `python app.py`
3. Send a POST request to `/api/v1/goal` with your target data.