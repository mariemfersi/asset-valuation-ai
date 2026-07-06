from dataclasses import dataclass, field
from typing import Optional, List


@dataclass
class Asset:

    # ---------- Identification ----------
    name: str
    asset_type: str

    # ---------- Description ----------
    location: Optional[str] = None
    age_years: Optional[int] = None
    surface: Optional[float] = None

    # ---------- Financial ----------
    replacement_cost: float = 0.0
    fair_value: float = 0.0
    insurance_value: float = 0.0

    # ---------- Market ----------
    market_value: Optional[float] = None

    # ---------- Valuation ----------
    depreciation_rate: float = 0.0

    # ---------- Metadata ----------
    sources: List[str] = field(default_factory=list)

    def to_dict(self):
        return {
            "name": self.name,
            "type": self.asset_type,
            "location": self.location,
            "age_years": self.age_years,
            "surface": self.surface,
            "replacement_cost": self.replacement_cost,
            "fair_value": self.fair_value,
            "insurance_value": self.insurance_value,
            "market_value": self.market_value,
            "depreciation_rate": self.depreciation_rate,
            "sources": self.sources,
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            name=data.get("name", ""),
            asset_type=data.get("type", ""),
            location=data.get("location"),
            age_years=data.get("age_years"),
            surface=data.get("surface"),
            replacement_cost=data.get("replacement_cost") or 0,
            fair_value=data.get("fair_value") or 0,
            insurance_value=data.get("insurance_value") or 0,
            market_value=data.get("market_value"),
            depreciation_rate=data.get("depreciation_rate") or 0,
            sources=data.get("sources", []),
        )