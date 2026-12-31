"""Public data contract for the EU VIES Batch VAT Validation workflow.

Production rate-limiting, retry queues, and historical status diffing are
maintained in a private repository and omitted from this preview.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

VatStatus = Literal["VALID", "INVALID", "UNAVAILABLE", "FORMAT_ERROR"]


@dataclass(frozen=True)
class VatCheckResult:
    country_code: str
    vat_number: str
    supplier_name: str
    status: VatStatus
    registered_name: str | None
    status_changed: bool
    checked_at: datetime


def run_vies_batch_check(supplier_csv_path: str) -> list[VatCheckResult]:
    """Validate EU supplier VAT numbers in batch and track status changes."""
    raise NotImplementedError(
        "Private commercial engine. Request a sample report or internal license."
    )
