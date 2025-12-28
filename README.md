# 🛡️ AI Brand Guardian

**Multi-Agent Cognitive Brand Perception Analysis System**

[![License: Proprietary](https://img.shields.io/badge/License-Proprietary-red.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![CrewAI](https://img.shields.io/badge/CrewAI-0.60.0-purple.svg)](https://www.crewai.com/)
[![Status](https://img.shields.io/badge/Status-Production--Ready-success.svg)]()

> **Transform noisy customer feedback into explainable, decision-ready intelligence**

AI Brand Guardian reconstructs how brands exist in customers' minds through cognitive perception analysis—going beyond sentiment to infer beliefs, expectations, and mental models.

---

## 📹 Demo Video

**Watch the full system demonstration:**

[![AI Brand Guardian Demo](https://img.shields.io/badge/▶️_Watch_Demo-YouTube-red?style=for-the-badge)](https://youtu.be/K8R2QlV2nlk)

---

## 📚 Documentation

- **[Technical Documentation (PDF)](docs/AI%20Brand%20Guardian%20Documentation.pdf)** - Complete system architecture and implementation details
- **[Presentation Slides (PDF)](docs/Project%20presentation.pdf)** - Executive overview and key insights

---

## 🎯 What Makes This Different?

| Traditional Tools | AI Brand Guardian |
|------------------|-------------------|
| ❌ Measures sentiment polarity | ✅ Reconstructs cognitive beliefs |
| ❌ Aggregates reviews | ✅ Multi-layer causal reasoning |
| ❌ Black-box conclusions | ✅ Explainable with audit trails |
| ❌ Single-agent NLP | ✅ Specialized multi-agent system |
| ❌ 2-3 weeks, $10K-50K | ✅ 3-4 minutes, $0.15 per analysis |

---

## 🚀 Key Features

### 🧠 **Cognitive Perception Analysis**
- Infers implicit beliefs, not just explicit sentiment
- Identifies unmet expectations and mental models
- Detects emotional undertones (disappointment vs. betrayal vs. delight)

### 🔍 **Multi-Source Signal Collection**
- Google Search, Reddit, Trustpilot, G2, YouTube, Twitter/X
- Credibility scoring and spam filtering
- 50-100 high-confidence signals per brand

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

## 💼 Business Value

### Cost Reduction
- **99.7% cost reduction** vs. traditional consulting
- **$10K-50K → $0.15** per analysis
- **2-3 weeks → 3-4 minutes** analysis time

### Strategic Impact
- ✅ Early churn detection before revenue loss
- ✅ Trust erosion alerts before brand damage
- ✅ Competitive positioning insights
- ✅ Prioritized action plans with clear ownership

### ROI Example
**Mid-size SaaS Company:**
- Traditional: 4 analyses/year × $25K = **$100K/year**
- AI Brand Guardian: 52 analyses/year × $0.15 = **$7.80/year**
- **Savings: $99,992 (99.99% reduction)**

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
2. Enter a brand name (e.g., "Tesla", "Apple", "Nike")
3. Check "Use public data" to enable web search
4. Click "Analyze Brand Perception"
5. Review insights, metrics, and AI recommendations

### API Endpoint

```bash
curl -X POST http://localhost:5000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "brand_name": "Tesla",
    "use_web_search": true
  }'
```

### Response Structure
```json
{
  "brand_name": "Tesla",
  "overview": {
    "total_signals": 87,
    "positive_percent": 65,
    "negative_percent": 35,
    "key_risks": 3
  },
  "positive_insights": [...],
  "negative_insights": [...],
  "recommendations": [...]
}
```

---

## 📊 Example Output

### Insights Generated
- **Quality Degradation** (Confidence: 85%)
  - "Customers report declining build quality in recent models"
  - Evidence: 12 signals across Reddit, Trustpilot
  
- **Trust Erosion** (Confidence: 78%)
  - "Expectation gap: customers expected premium service, received delayed responses"
  - Unmet expectation: "Same-day customer support for luxury brand"

### Actions Generated
1. **Implement Quality Monitoring**
   - Owner: Product Team
   - Timeline: Q1 2026
   - Metric: Reduce quality complaints by 30%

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

- English-first language support
- Public data sources only (no private datasets)
- Correlation-based inference (not causal proof)
- No horizontal scaling (single-instance deployment)

---

## 🗺️ Roadmap

### Q1 2026
- [ ] Multi-language support (Arabic, Spanish, French)
- [ ] Faster parallel agent execution
- [ ] PostgreSQL persistent storage
- [ ] Redis caching layer

### Q2 2026
- [ ] Trend tracking and benchmarking
- [ ] Competitive comparison dashboard
- [ ] Enterprise SSO integration
- [ ] Custom data source connectors

### Q3 2026
- [ ] Kubernetes deployment
- [ ] Real-time perception monitoring
- [ ] Slack/Teams integration
- [ ] PDF report generation

---

## 🤝 Contributing

This is a **proprietary educational project**. Contributions are not accepted at this time.

For questions or collaboration inquiries, please contact: **Nevine A. K. Fakhreddin**

---

## 📄 License

**Proprietary License – Educational Evaluation Only**

Copyright © 2025 Nevine A. K. Fakhreddin. All Rights Reserved.

This software is proprietary and confidential. See [LICENSE](LICENSE) for full terms.

**Key Restrictions:**
- ❌ No commercial use
- ❌ No redistribution
- ❌ No modification without permission
- ✅ Educational evaluation only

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
- 🎥 Video Demo: [YouTube](https://youtu.be/K8R2QlV2nlk)

---

<div align="center">

**Made with ❤️ by Nevine A. K. Fakhreddin**

*Transforming noisy feedback into explainable intelligence*

</div>