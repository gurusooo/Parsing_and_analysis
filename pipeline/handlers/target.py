import re
import numpy as np
from pipeline.base import Handler
from pipeline.context import PipelineContext


class TargetExtractionHandler(Handler):
    def _process(self, context: PipelineContext) -> PipelineContext:
        if context.df is None:
            raise RuntimeError("DataFrame is not loaded")

        salary = (
            context.df["ЗП"]
            .str.replace(r"\D+", "", regex=True)
            .astype(int)
        )

        context.y = salary.to_numpy()
        context.df = context.df.drop(columns=["ЗП"])
        return context
