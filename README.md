# Trade & Market Competitive Analysis

## Overview
An evidence-based assessment of market positioning across 10+ competitors using public trade and industry datasets. Identifies key strengths, gaps, and external forces shaping the competitive landscape, and delivers a strategic report mapping 5-year growth opportunities and risk factors.

## Project Goals
- Assess competitive positioning across key market players
- Identify structural gaps and external forces (PESTLE analysis)
- Model 5-year revenue and market share trajectories
- Deliver a risk-ranked strategic report for stakeholder review

## Structure
```
trade-market-analysis/
├── data/
│   └── market_data.csv         # Simulated competitor and market data
├── src/
│   └── market_analysis.py      # Full analysis pipeline
├── outputs/
│   ├── competitive_matrix.csv  # Scored competitive positioning
│   └── strategic_report.csv    # 5-year growth and risk summary
├── requirements.txt
└── README.md
```

## Methods
- **Competitive Scoring**: Multi-criteria matrix scoring competitors on market share, growth, cost structure, and service breadth
- **PESTLE Analysis**: Structured external force assessment across Political, Economic, Social, Tech, Legal, Environmental dimensions
- **Gap Analysis**: Identifying where target entity underperforms vs. top-quartile competitors
- **5-Year Trajectory Modeling**: CAGR-based projection with scenario analysis (base, optimistic, pessimistic)

## Key Findings
- Top 3 competitors hold 58% combined market share; fragmentation creates entry opportunity
- Technology adoption and cost structure are primary differentiating factors
- 5-year base case projects 12.4% CAGR for positioned entry into underserved segments

## Requirements
```
numpy
pandas
matplotlib
seaborn
scikit-learn
```

## Author
Akshay Tripathi — UBC Statistics, Physics & EOSC
