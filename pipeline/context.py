from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import pandas as pd
import numpy as np


@dataclass
class PipelineContext:
    source_path: Path
    df: Optional[pd.DataFrame] = None
    X: Optional[np.ndarray] = None
    y: Optional[np.ndarray] = None
