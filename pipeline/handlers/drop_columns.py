from pipeline.base import Handler
from pipeline.context import PipelineContext


class DropUnusedColumnsHandler(Handler):
    def _process(self, context: PipelineContext) -> PipelineContext:
        if context.df is None:
            raise RuntimeError("DataFrame is not loaded")

        context.df = context.df.drop(columns=["Unnamed: 0"], errors="ignore")
        return context
