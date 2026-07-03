from dataclasses import dataclass, field


@dataclass
class Asset:
    id: str
    name: str
    type: str

    age_years: int | None
    replacement_cost: float | None
    location: str | None

    sources: list[str] = field(default_factory=list)

    depreciation_rate: float = 0.0
    fair_value: float = 0.0
    insurance_value: float = 0.0