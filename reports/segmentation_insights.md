# Customer segmentation insights

Input: 2,018 customers. All six spending categories are included.
Best silhouette k=2 (0.436); selected k=4 (0.392) for interpretable marketing groups.

## Profiles and proposed actions

- **High-Value Active:** 426 customers (21.1%); mean recency 22.9 days, purchases 19.7, spend 1190.44; 41.3% of spend. Reward loyalty; test premium bundles.
- **High-Value At Risk:** 469 customers (23.2%); mean recency 73.3 days, purchases 19.2, spend 1175.62; 44.9% of spend. Test personalized win-back offers with a holdout.
- **Low-Value Active:** 559 customers (27.7%); mean recency 23.6 days, purchases 7.2, spend 154.60; 7.0% of spend. Test affordable bundles and cross-sells.
- **Low-Value Inactive:** 564 customers (27.9%); mean recency 73.3 days, purchases 7.0, spend 145.61; 6.7% of spend. Test low-cost reactivation; cap contact frequency.

## Limitations
Recency labels do not predict churn. Spend is not profit or lifetime value. Purchase-count time window is unspecified. K-Means is sensitive to scaling, skew and correlated features; four clusters prioritize business interpretability. Validate proposed actions with randomized experiments.
