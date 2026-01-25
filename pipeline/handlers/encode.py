import pandas as pd

from pipeline.base import Handler
from pipeline.context import PipelineContext


class EncodingHandler(Handler):
    def _process(self, context: PipelineContext) -> PipelineContext:
        df = context.df.copy()

        for col in df.columns:
            if pd.api.types.is_string_dtype(df[col]):
                df[col] = df[col].str.strip()

                df[col] = df[col].fillna("UNKNOWN")

                df[col], _ = pd.factorize(df[col])

        df = df.astype("float32")

        context.df = df
        return context
