import numpy as np
from pipeline.base import Handler
from pipeline.context import PipelineContext


class ToNumpyHandler(Handler):
    def _process(self, context: PipelineContext) -> PipelineContext:
        if context.df is None:
            raise RuntimeError("DataFrame is not loaded")

        context.X = context.df.to_numpy(dtype=np.float32)
        context.y = context.y.astype(np.float32)
        return context
