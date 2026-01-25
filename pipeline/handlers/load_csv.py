import pandas as pd
from pipeline.base import Handler
from pipeline.context import PipelineContext


class LoadCSVHandler(Handler):
    def _process(self, context: PipelineContext) -> PipelineContext:
        context.df = pd.read_csv(context.source_path)
        return context
