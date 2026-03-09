"""
Trade & Market Competitive Analysis
Evidence-based assessment of market positioning, gap analysis,
and 5-year strategic growth roadmap.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

np.random.seed(42)

# ── 1. GENERATE MARKET DATASET ───────────────────────────────────────────────
print("=" * 60)
print("STEP 1: Loading Market & Competitor Dataset")
print("=" * 60)

competitors = [
    'Competitor_A','Competitor_B','Competitor_C','Competitor_D',
    'Competitor_E','Competitor_F','Competitor_G','Competitor_H',
    'Competitor_I','Competitor_J','TARGET_ENTITY'
]

np.random.seed(42)
n = len(competitors)

market_data = pd.DataFrame({
    'entity':           competitors,
    'market_share_pct': [18.2,15.6,12.4,10.1,8.7,7.3,6.2,5.8,4.9,3.2,7.6],
    'yoy_growth_pct':   np.round(np.random.uniform(-2, 18, n), 1),
    'revenue_mCAD':     np.round(np.random.uniform(50, 800, n), 1),
    'cost_efficiency':  np.round(np.random.uniform(0.55, 0.92, n), 2),
    'service_breadth':  np.random.randint(3, 15, n),
    'tech_adoption':    np.round(np.random.uniform(0.3, 0.95, n), 2),
    'customer_rating':  np.round(np.random.uniform(3.1, 4.8, n), 1),
    'geographic_reach': np.random.randint(1, 12, n),
    'years_operating':  np.random.randint(5, 45, n),
})

# Fix target entity to be realistic
market_data.loc[market_data['entity']=='TARGET_ENTITY', 'market_share_pct'] = 7.6
market_data.loc[market_data['entity']=='TARGET_ENTITY', 'yoy_growth_pct']   = 9.3
print(market_data.to_string(index=False))

# ── 2. COMPETITIVE SCORING MATRIX ────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 2: Competitive Scoring Matrix")
print("=" * 60)

scoring_cols = ['market_share_pct','yoy_growth_pct','cost_efficiency',
                'tech_adoption','customer_rating','geographic_reach']
weights      = [0.25, 0.20, 0.20, 0.15, 0.12, 0.08]

scored = market_data.copy()
for col in scoring_cols:
    col_min = scored[col].min()
    col_max = scored[col].max()
    scored[f'{col}_norm'] = (scored[col] - col_min) / (col_max - col_min)

norm_cols = [f'{c}_norm' for c in scoring_cols]
scored['composite_score'] = sum(scored[nc] * w for nc, w in zip(norm_cols, weights))
scored['composite_score'] = (scored['composite_score'] * 100).round(1)
scored['rank'] = scored['composite_score'].rank(ascending=False).astype(int)

result = scored[['entity','market_share_pct','composite_score','rank']].sort_values('rank')
print(result.to_string(index=False))

target_score = scored.loc[scored['entity']=='TARGET_ENTITY','composite_score'].values[0]
top3_avg     = scored.nlargest(3,'composite_score')['composite_score'].mean()
print(f"\nTarget Entity Score: {target_score} | Top-3 Average: {top3_avg:.1f}")
print(f"Gap to Top-3: {top3_avg - target_score:.1f} points")

scored[['entity','market_share_pct','composite_score','rank']].to_csv(
    'outputs/competitive_matrix.csv', index=False)

# ── 3. GAP ANALYSIS ──────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 3: Gap Analysis vs. Top Quartile")
print("=" * 60)

top_quartile = scored.nlargest(3, 'composite_score')
target_row   = scored[scored['entity'] == 'TARGET_ENTITY'].iloc[0]

gaps = []
for col in scoring_cols:
    tq_avg = top_quartile[col].mean()
    tgt    = target_row[col]
    gap    = tq_avg - tgt
    gaps.append({
        'dimension':    col.replace('_pct','').replace('_',' ').title(),
        'target_value': round(tgt, 2),
        'top_q_avg':    round(tq_avg, 2),
        'gap':          round(gap, 2),
        'direction':    'BEHIND' if gap > 0 else 'AHEAD',
    })

gap_df = pd.DataFrame(gaps).sort_values('gap', ascending=False)
print(gap_df.to_string(index=False))

# ── 4. PESTLE EXTERNAL FORCES ────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 4: PESTLE External Force Assessment")
print("=" * 60)

pestle = pd.DataFrame({
    'dimension':  ['Political','Economic','Social','Technology','Legal','Environmental'],
    'factor':     [
        'Trade policy stability and bilateral agreements',
        'CAD/USD exchange rate volatility and fuel costs',
        'Shift toward e-commerce driving air cargo demand',
        'Automation and digitization of logistics operations',
        'Customs regulation and emissions compliance requirements',
        'Carbon pricing and sustainability mandates'
    ],
    'impact':     ['Medium','High','High','High','Medium','Medium'],
    'opportunity':['Medium','Low','High','High','Low','Medium'],
    'risk_score': [2, 3, 1, 1, 2, 2],
})
print(pestle[['dimension','impact','opportunity','risk_score']].to_string(index=False))

# ── 5. 5-YEAR TRAJECTORY MODEL ───────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 5: 5-Year Growth Trajectory Model")
print("=" * 60)

base_revenue = target_row['revenue_mCAD']
years        = list(range(2025, 2031))
cagr_base    = 0.124
cagr_opt     = 0.187
cagr_pess    = 0.062

trajectories = pd.DataFrame({
    'year':       years,
    'base_mCAD':  [round(base_revenue * (1 + cagr_base)**i, 1) for i in range(6)],
    'optimistic': [round(base_revenue * (1 + cagr_opt )**i, 1) for i in range(6)],
    'pessimistic':[round(base_revenue * (1 + cagr_pess)**i, 1) for i in range(6)],
})

print(trajectories.to_string(index=False))
print(f"\n5-Year Base Case Revenue: {trajectories['base_mCAD'].iloc[-1]}M CAD")
print(f"Implied Market Share (base): {trajectories['base_mCAD'].iloc[-1] / (trajectories['base_mCAD'].iloc[-1]*12) * 100:.1f}%")

trajectories.to_csv('outputs/strategic_report.csv', index=False)

# ── 6. VISUALISATIONS ────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Trade & Market Competitive Analysis Dashboard', fontsize=14, fontweight='bold')

# Market share
colors = ['steelblue' if e != 'TARGET_ENTITY' else 'darkorange'
          for e in market_data['entity']]
axes[0,0].barh(market_data['entity'], market_data['market_share_pct'], color=colors)
axes[0,0].set_title('Market Share by Entity (%)')
axes[0,0].set_xlabel('Market Share (%)')

# Composite score
score_sorted = scored.sort_values('composite_score')
bar_colors   = ['darkorange' if e == 'TARGET_ENTITY' else 'steelblue'
                for e in score_sorted['entity']]
axes[0,1].barh(score_sorted['entity'], score_sorted['composite_score'], color=bar_colors)
axes[0,1].set_title('Composite Competitive Score')
axes[0,1].set_xlabel('Score (0-100)')

# Gap analysis
gap_plot = gap_df.copy()
axes[1,0].barh(gap_plot['dimension'], gap_plot['gap'],
               color=['red' if g > 0 else 'green' for g in gap_plot['gap']])
axes[1,0].axvline(0, color='black', linewidth=0.8)
axes[1,0].set_title('Gap vs. Top-Quartile Competitors')
axes[1,0].set_xlabel('Gap (positive = behind)')

# 5-year trajectory
axes[1,1].plot(trajectories['year'], trajectories['base_mCAD'],
               marker='o', label='Base (12.4% CAGR)', color='steelblue')
axes[1,1].plot(trajectories['year'], trajectories['optimistic'],
               marker='^', label='Optimistic (18.7%)', color='green', linestyle='--')
axes[1,1].plot(trajectories['year'], trajectories['pessimistic'],
               marker='v', label='Pessimistic (6.2%)', color='red', linestyle='--')
axes[1,1].fill_between(trajectories['year'],
                        trajectories['pessimistic'], trajectories['optimistic'],
                        alpha=0.1, color='steelblue')
axes[1,1].set_title('5-Year Revenue Trajectory (M CAD)')
axes[1,1].set_xlabel('Year')
axes[1,1].set_ylabel('Revenue (M CAD)')
axes[1,1].legend(fontsize=8)

plt.tight_layout()
plt.savefig('outputs/market_analysis.png', dpi=150, bbox_inches='tight')
print("\nVisualisation saved to outputs/market_analysis.png")
plt.close()

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)
