# Insurance Premium Engine with Template Method

## Problem Description

Create an abstract `Policy` with a fixed premium workflow and implement
`HealthPolicy` and `MotorPolicy` with product-specific steps.

## Industry Scenario

An insurer sells health and motor policies. Both follow the same premium
workflow, but each step differs by product.

## Solution

- `Policy.premium()` is the template method.
- The workflow is fixed: `base_premium() + risk_loading() - discounts()`.
- `HealthPolicy` calculates base premium from sum insured and adds age/smoker
  loading.
- `MotorPolicy` calculates base premium from IDV and applies no-claim bonus.

## Sample Input

```python
HealthPolicy(age=45, sum_insured=500000, smoker=True).premium()
MotorPolicy(idv=600000, ncb_pct=20).premium()
```

## Sample Output

```text
7500.0
14400.0
```

Calculation for health: base 5000 plus age load 1000 plus smoker load 1500
equals 7500. Motor: base 18000 minus 20 percent equals 14400.

## How to Run

```bash
cd t08-Inheritance/t08-p05-insurance-premium-template-method
uv run premium-demo
```

## Learning Outcome

Learned the Template Method pattern: keep the workflow fixed in the base class
and let subclasses provide the variable steps.
