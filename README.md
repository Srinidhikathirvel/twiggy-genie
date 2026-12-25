# Twiggy Genie 🍔

### AI-Powered Food Ordering Assistant using MCP

Twiggy Genie is an AI-powered food ordering platform built for the India AI Open Round 2 AI Engineer Build challenge. It enables users to discover restaurants, explore menus, manage carts, and place food orders through an MCP-enabled assistant.

## 🚀 Features

- Search restaurants by city.
- Browse restaurant menus and dishes.
- Filter dishes based on dietary preferences.
- Check food allergen restrictions.
- Add dishes to the cart.
- Preview orders before confirmation.
- Place and cancel orders.
- Validate food safety restrictions.
- MCP integration for AI assistant interaction.
- Frontend interface for interacting with the application.

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI
- **AI / ML:** Scikit-learn (where applicable)
- **Protocol:** Model Context Protocol (MCP)
- **Frontend:** HTML, CSS, JavaScript
- **Data:** JSON

## 📁 Project Structure

```text
twiggy-genie/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── mcp_server.py
│   ├── data_loader.py
│   ├── user_service.py
│   ├── restaurant_service.py
│   ├── menu_service.py
│   ├── cart_service.py
│   ├── order_service.py
│   ├── safety_service.py
│   └── test_*.py
│
├── dataset/
│   ├── restaurants.json
│   ├── dishes.json
│   ├── intents.json
│   └── README.md
│
├── frontend/
│   └── index.html
│
├── evaluate.py
├── evaluation_report.json
├── ARCHITECTURE.md
├── .gitignore
└── README.md
```

## ⚙️ Setup and Run

### 1. Clone the repository

```bash
git clone https://github.com/Srinidhikathirvel/twiggy-genie.git
cd twiggy-genie
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```


### 5. Start the backend

```bash
uvicorn backend.main:app --reload
```

### 6. Open API documentation

Visit:

http://127.0.0.1:8000/docs

### 7. Start the MCP Server

Run the MCP server in a separate terminal:

```bash
python -m backend.mcp_server
```

The MCP server runs using Streamable HTTP transport at:

```text
http://localhost:8001/mcp
```

### 8. Verify MCP Connection

Remote MCP Server Endpoint:

```text
https://twiggy-genie-mcp-e6gq.onrender.com/mcp
```
## 🌐 Live Demo

- **Frontend:** https://twiggy-genie-frontend-gj7y.onrender.com
- **REST API:** https://twiggy-genie-dzlk.onrender.com
- **API Documentation:** https://twiggy-genie-dzlk.onrender.com/docs
- **MCP Server:** https://twiggy-genie-mcp-e6gq.onrender.com/mcp

MCP transport: Streamable HTTP.

## 🧪 Evaluation

The project includes an evaluation script and evaluation report for testing supported user intents.

Run:

```bash
python evaluate.py
```
## ✅ Feature Status and Testing

| Feature | Status |
|---|---|
| Restaurant Search | Tested |
| Menu Retrieval | Tested |
| Dietary and Allergen Safety | Tested |
| Cart Management | Tested |
| Order Preview | Tested |
| Place Order | Tested |
| Track Order | Tested |
| Cancel Order | Tested |
| Remote MCP Connection | Tested |
| MCP Tools | 9/9 Tested |

All 9 remote MCP tools were successfully tested using MCP Inspector with Streamable HTTP transport.

The evaluation report currently records 17 PASS, 0 FAIL, and 8 NOT_TESTED intents. Further intent testing is pending.

## 📊 Dataset

The project uses the challenge-provided dataset containing:

- 120 restaurants
- 3,000 dishes
- 40 sample user intents
- 6 Indian cities

## 🤖 AI Usage Log

AI assistance was used during development for:

- Understanding and implementing MCP integration.
- Debugging Python, FastAPI, and deployment issues.
- Improving project documentation.
- Troubleshooting remote MCP tool execution.

Tools used: ChatGPT and MCP Inspector.

All implementation, integration, testing, and deployment decisions were reviewed by the project author.

## 👩‍💻 Author

**Srinidhi Kathirvel**

Computer and Communication Engineering

GitHub: [Srinidhikathirvel](https://github.com/Srinidhikathirvel)

---

*Built for India AI Open Round 2 – AI Engineer Build Challenge.*
