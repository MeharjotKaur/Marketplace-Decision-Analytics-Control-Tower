import numpy as np
import pandas as pd


def robust_kpi_exceptions(
    monthly: pd.DataFrame, threshold: float = 3.5, minimum_orders: int = 500
) -> pd.DataFrame:
    # Very small launch/closure months create meaningless percentage changes.
    monthly = monthly.loc[monthly["orders"] >= minimum_orders].copy().reset_index(drop=True)
    metrics = ["gmv", "orders", "average_order_value", "late_delivery_rate", "cancellation_rate"]
    records = []
    for metric in metrics:
        values = monthly[metric].astype(float)
        changes = values.pct_change(fill_method=None).replace([np.inf, -np.inf], np.nan)
        median = changes.median()
        mad = (changes - median).abs().median()
        scores = 0.6745 * (changes - median) / mad if mad and not np.isnan(mad) else pd.Series(0.0, index=changes.index)
        for idx in monthly.index[scores.abs() > threshold]:
            records.append({
                "month": monthly.loc[idx, "purchase_month"],
                "metric": metric,
                "metric_value": values.loc[idx],
                "month_over_month_change": changes.loc[idx],
                "robust_z_score": scores.loc[idx],
                "severity": "HIGH" if abs(scores.loc[idx]) >= 5 else "MEDIUM",
            })
    return pd.DataFrame(records, columns=[
        "month", "metric", "metric_value", "month_over_month_change", "robust_z_score", "severity"
    ])
