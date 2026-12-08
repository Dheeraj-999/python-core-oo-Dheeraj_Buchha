"""Insurance premium calculation using the Template Method pattern."""

from abc import ABC, abstractmethod


class Policy(ABC):
    """Base policy defines the fixed premium workflow."""

    def premium(self) -> float:
        """
        Template method.

        The workflow stays the same for every policy:
        base premium + risk loading - discounts.
        """
        base = self.base_premium()
        risk = self.risk_loading()
        discount = self.discounts()
        return base + risk - discount

    @abstractmethod
    def base_premium(self) -> float:
        """Return the base premium for the policy."""

    @abstractmethod
    def risk_loading(self) -> float:
        """Return extra risk cost for the policy."""

    @abstractmethod
    def discounts(self) -> float:
        """Return discount amount for the policy."""


class HealthPolicy(Policy):
    """Health policy premium based on age and smoker status."""

    def __init__(self, age: int, sum_insured: float, smoker: bool) -> None:
        self.age = age
        self.sum_insured = sum_insured
        self.smoker = smoker

    def base_premium(self) -> float:
        # Base premium is 1 percent of sum insured.
        return self.sum_insured * 0.01

    def risk_loading(self) -> float:
        base = self.base_premium()
        loading = 0.0

        # Age 40 and above adds 20 percent of base.
        if self.age >= 40:
            loading += base * 0.20

        # Smokers add 30 percent of base.
        if self.smoker:
            loading += base * 0.30

        return loading

    def discounts(self) -> float:
        # No discounts in this sample.
        return 0.0


class MotorPolicy(Policy):
    """Motor policy premium based on IDV and no-claim bonus."""

    def __init__(self, idv: float, ncb_pct: float) -> None:
        self.idv = idv
        self.ncb_pct = ncb_pct

    def base_premium(self) -> float:
        # Base premium is 3 percent of IDV.
        return self.idv * 0.03

    def risk_loading(self) -> float:
        # No extra risk loading in this sample.
        return 0.0

    def discounts(self) -> float:
        # No-claim bonus reduces the base premium.
        return self.base_premium() * (self.ncb_pct / 100)
