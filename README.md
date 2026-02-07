# 🛡️ AI Brand Guardian

"Churn Prevention for Trading Platforms"

**Transform noisy customer feedback into explainable, decision-ready intelligence**

AI Brand Guardian reconstructs how brands exist in customers' minds through cognitive perception analysis—going beyond sentiment to infer beliefs, expectations, and mental models.

---

## 📹 Demo Video
**Watch the full system demonstration:**
Not yet Released

---

## 📚 Documentation
[View Full Documentation](./docs/AI-Brand-Guardian-Documentaion.pdf)

---

## 🎯 What Makes This Different for Trading Platforms?

| Traditional Tools | AI Brand Guardian |
|------------------|-------------------|
| ❌ Generic sentiment analysis | ✅ Trading-specific belief detection |
| ❌ Misses churn signals | ✅ 30-day early churn warning |
| ❌ Black-box conclusions | ✅ Explainable with trader quotes |
| ❌ Manual research (weeks) | ✅ Automated analysis (minutes) |
| ❌ Generic patterns | ✅ Withdrawal trust, regulatory concerns |

---

## 🚀 Key Features

### 🎯 **Trading Platform Specialization**
- Withdrawal trust erosion detection
- Regulatory perception monitoring (VFSC vs FCA)
- Competitive switching signals (eToro, Plus500)
- Platform manipulation belief analysis
- Broker-specific data sources (ForexPeaceArmy, Reddit r/Forex)

### 🧠 **Cognitive Perception Analysis**
- Infers implicit beliefs, not just explicit sentiment
- Identifies unmet expectations and mental models
- Detects emotional undertones (disappointment vs. betrayal vs. delight)

### 🔍 **Multi-Source Signal Collection**
- **Trading-Specific:** ForexPeaceArmy, BrokerNotes, Reddit r/Forex
- **General:** Trustpilot, YouTube, Twitter/X, Google Search
- Credibility scoring and spam filtering
- 50-100 high-confidence signals per analysis

### 🤖 **Multi-Agent Architecture**
- **Perception Agent**: Signal collection & credibility filtering
- **Reasoning Agent**: Cognitive inference (Claude Sonnet 4)
- **Planning Agent**: Strategic plan generation
- **Action Agent**: Executable action creation (Gemini Flash)

### 📊 **Explainable Intelligence**
- Full traceability: raw signal → insight → recommendation
- Confidence scores (0.0-1.0) for every insight
- Evidence-backed conclusions with customer quotes

### ⚡ **Production-Ready**
- Rate limiting (10 analyses/day/IP)
- Budget controls ($1/day default)
- Langfuse observability integration
- Security validation (XSS prevention, input sanitization)

---

## 💼 Business Value for Trading Platforms

### Early Churn Prevention
- Detect switching signals 30 days before traders leave
- Identify withdrawal trust erosion before mass exodus
- Track regulatory perception issues (offshore license concerns)
- Monitor competitive threats (eToro, Plus500)

### Cost Efficiency
- **$0.15** per analysis vs manual customer research
- **3-4 minutes** vs weeks of data collection
- Automated monitoring vs hiring analysts

### Demonstrated on Deriv
Built for Deriv AI Talent Sprint 2026, analyzing real customer feedback to identify:
- Withdrawal delays creating "intentional hold" beliefs
- VFSC license safety concerns vs FCA competitors
- Competitive feature gaps (social trading, copy trading)

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Web Interface (Flask)                   │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Orchestration Layer (CrewAI)                │
└─────────┬──────────┬──────────┬──────────┬──────────────┘
          │          │          │          │
┌─────────▼──┐  ┌───▼─────┐  ┌─▼────────┐  ┌─▼──────────┐
│ Perception │  │Reasoning│  │ Planning │  │   Action   │
│   Agent    │  │ Agent   │  │  Agent   │  │   Agent    │
│ (Rule-     │  │(Claude  │  │(Claude/  │  │  (Gemini   │
│  Based)    │  │Sonnet 4)│  │ Gemini)  │  │   Flash)   │
└─────┬──────┘  └────┬────┘  └────┬─────┘  └─────┬──────┘
      │              │             │              │
┌─────▼──────────────▼─────────────▼──────────────▼──────┐
│  External Data Sources (Serper API, Reddit, etc.)      │
└────────────────────────────────────────────────────────┘
```

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Orchestration** | CrewAI 0.60.0 | Multi-agent coordination |
| **Deep Reasoning** | Claude Sonnet 4 | Cognitive inference & belief extraction |
| **Fast Output** | Gemini 1.5 Flash | Structured action generation |
| **Web Framework** | Flask 3.0 | API and web interface |
| **Search** | Serper API | Web search integration |
| **Observability** | Langfuse | LLM call tracing & monitoring |
| **Security** | Rate limiting, XSS prevention | Production-grade protection |

---

## 📦 Installation

### Prerequisites
- Python 3.11+
- API Keys: `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `SERPER_API_KEY`

### Quick Start

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-brand-guardian.git
cd ai-brand-guardian
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env and add your API keys:
# ANTHROPIC_API_KEY=your_key_here
# GEMINI_API_KEY=your_key_here
# SERPER_API_KEY=your_key_here
# SECRET_KEY=your_secret_key_here
```

5. **Run the application**
```bash
python app.py
```

6. **Access the web interface**
```
http://localhost:5000
```

---

## 🎮 Usage

### Web Interface
1. Navigate to `http://localhost:5000`
2. Enter a brand name (e.g., "Deriv", "eToro", "Plus500")
3. Check "Use public data" to enable web search
4. Click "Analyze Brand Perception"
5. Review insights, metrics, and AI recommendations

### API Endpoint

```bash
curl -X POST http://localhost:5000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "brand_name": "Deriv",
    "use_web_search": true
  }'
```

### Response Structure
```json
{
  "brand_name": "Deriv",
  "overview": {
    "total_signals": 5,
    "positive_percent": 11,
    "negative_percent": 22,
    "key_risks": 1
  },
  "positive_insights": [
    {
      "topic": "Service Strength",
      "description": "Strong customer support perception",
      "score": 85
    }
  ],
  "negative_insights": [
    {
      "topic": "Operational Pain",
      "description": "Customers experience delivery delays",
      "score": 72
    },
    {
      "topic": "Pricing Uncertainty",
      "description": "Value proposition unclear",
      "score": 59
    }
  ],
  "recommendations": [
    "Pricing Transparency Overhaul",
    "Implement Value-Based Pricing Anchors",
    "Amplify Customer Support Excellence",
    "Address Brand Monitoring Perception"
  ]
}
```

---

## 📊 Example Output (Deriv Analysis)

**Analysis results will be demonstrated during the live demo.**

The system detects:
- Withdrawal trust issues from public complaints
- Regulatory perception gaps (VFSC vs FCA)
- Competitive switching signals (eToro mentions)
- Platform manipulation beliefs
- Support responsiveness concerns

Each insight includes:
- Evidence (trader quotes)
- Confidence score
- Root cause analysis
- Specific action recommendations

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run specific test suite
pytest tests/test_reasoning.py

# Run with coverage
pytest --cov=agents --cov-report=html
```

---

## 🔒 Security Features

- ✅ Input sanitization (XSS prevention)
- ✅ Rate limiting (10 analyses/day per IP)
- ✅ Budget controls ($1/day default)
- ✅ Environment variable protection
- ✅ Secure secret key management
- ✅ CORS configuration

---

## 📈 Performance

| Metric | Value |
|--------|-------|
| **Analysis Time** | 3-4 minutes |
| **API Cost** | $0.10-0.15 per analysis |
| **Signal Collection** | 30-60 seconds |
| **Insight Extraction** | 60-90 seconds |
| **Plan Generation** | 20-30 seconds |
| **Action Creation** | 20-30 seconds |

---

## 🚧 Current Limitations

- Language Support: Optimized for English-first datasets; multi-lingual processing is currently restricted.
- Data Privacy: Restricted to public data sources; no integration for private or proprietary datasets.
- Analytical Scope: Insights are based on correlation-based inference, not definitive causal proof.
- Scalability: Designed for single-instance deployment; no native support for horizontal scaling.


## 🤝 Contributing
For questions or collaboration inquiries, please contact: **Nevine A. K. Fakhreddin**

---

## 📄 License

**Open Source - Built for Deriv AI Talent Sprint**
Copyright © 2026 Nevine A. K. Fakhreddin
This project was created for the Deriv AI Talent Sprint 2026 hackathon.

**Usage:**
- ✅ Educational and evaluation purposes
- ✅ Demonstration and portfolio use
- ✅ Learning and research
- ⚠️ Commercial use requires discussion with author

---

## 👤 Author

**Nevine A. K. Fakhreddin**

- 📧 Email: nevine.fakhereddin.99@hotmail.com
- 💼 LinkedIn: [www.linkedin.com/in/nevine-fakhereddin](https://www.linkedin.com/in/nevine-fakhereddin)
- 🐙 GitHub: [NevineAKF](https://github.com/NevineAKF)

---

## 🙏 Acknowledgments

- **Anthropic** for Claude Sonnet 4 API
- **Google** for Gemini 1.5 Flash API
- **CrewAI** for multi-agent framework
- **Langfuse** for observability tools

---

## 📞 Support

For technical support or evaluation inquiries:
- 📧 Email: [nevine.fakhereddin.99@hotmail.com](mailto:nevine.fakhereddin.99@hotmail.com)
- 📚 Documentation: [View Documentation](docs/)
- 🎥 Video Demo: [Coming Soon]

---




**Made with ❤️ by Nevine A. K. Fakhreddin**


