# Model Selection Guide

## Choosing the Right Model

This guide helps you select the optimal anomaly detection model for your use case.

## Quick Reference

| Use Case | Recommended Model | Why |
|----------|------------------|-----|
| High-volume screening | Isolation Forest | Fast, scalable |
| Pattern detection | AutoEncoder | Learns complex patterns |
| Unknown fraud types | Deep SVDD | One-class learning |
| Production deployment | LSCP Ensemble | Best accuracy |
| Semi-supervised | XGBOD | Uses labeled data |

## Detailed Model Comparison

### Isolation Forest

**Best for:** Initial screening, high-volume data

**Pros:**
- Very fast training and inference
- No assumptions about data distribution
- Handles high-dimensional data well
- Low memory footprint

**Cons:**
- May miss subtle anomalies
- Sensitive to contamination parameter

**Configuration:**
```python
{
    "n_estimators": 100,      # More trees = better but slower
    "contamination": 0.05,    # Expected fraud rate
    "max_samples": "auto"     # Subsample size
}
```

### Local Outlier Factor (LOF)

**Best for:** Dense data, local anomalies

**Pros:**
- Captures local density variations
- Good for clustered data
- Interpretable (neighbor-based)

**Cons:**
- Slower for large datasets
- Sensitive to k parameter
- Memory intensive

**Configuration:**
```python
{
    "n_neighbors": 20,        # Neighborhood size
    "contamination": 0.05,
    "metric": "minkowski"
}
```

### AutoEncoder

**Best for:** Complex pattern recognition, feature learning

**Pros:**
- Learns non-linear patterns
- Automatic feature extraction
- Good reconstruction-based anomaly detection

**Cons:**
- Requires more data
- Longer training time
- Hyperparameter tuning needed

**Configuration:**
```python
{
    "hidden_neurons": [64, 32, 32, 64],
    "epochs": 100,
    "learning_rate": 0.001,
    "dropout": 0.2
}
```

### Deep SVDD

**Best for:** One-class classification, novel anomaly detection

**Pros:**
- No anomaly examples needed
- Deep feature learning
- Compact decision boundary

**Cons:**
- Sensitive to hyperparameters
- May suffer from hypersphere collapse
- Requires careful initialization

### Ensemble (LSCP)

**Best for:** Production deployment, maximum accuracy

**Pros:**
- Combines multiple models
- Locally adaptive
- Robust to individual model failures

**Cons:**
- Slower inference
- More complex deployment
- Higher resource usage

## Decision Tree

```
                    ┌─────────────────┐
                    │ Have labeled    │
                    │ fraud examples? │
                    └────────┬────────┘
                             │
              ┌──────────────┴──────────────┐
              │ Yes                          │ No
              ▼                              ▼
    ┌─────────────────┐           ┌─────────────────┐
    │ Use XGBOD or    │           │ Data size?      │
    │ supervised      │           └────────┬────────┘
    │ ensemble        │                    │
    └─────────────────┘      ┌─────────────┴─────────────┐
                             │ < 100K            │ > 100K
                             ▼                   ▼
                   ┌─────────────────┐ ┌─────────────────┐
                   │ AutoEncoder or  │ │ Isolation       │
                   │ Deep SVDD       │ │ Forest          │
                   └─────────────────┘ └─────────────────┘
```

## Performance Tips

1. **Start Simple**: Begin with Isolation Forest
2. **Validate**: Use held-out data with known fraud
3. **Ensemble**: Combine models for production
4. **Monitor**: Track model drift over time
5. **Retrain**: Update models regularly
