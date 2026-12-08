"""Run the insurance premium template method sample."""

from .policies import HealthPolicy, MotorPolicy, Policy

__all__ = ["HealthPolicy", "MotorPolicy", "Policy", "main"]


def main() -> None:
    """Print the sample premium values."""
    print(HealthPolicy(age=45, sum_insured=500000, smoker=True).premium())
    print(MotorPolicy(idv=600000, ncb_pct=20).premium())


if __name__ == "__main__":
    main()
