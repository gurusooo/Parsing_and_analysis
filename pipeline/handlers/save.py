import numpy as np
from pipeline.base import Handler
from pipeline.context import PipelineContext


class SaveNpyHandler(Handler):
    def _process(self, context: PipelineContext) -> PipelineContext:
        base_path = context.source_path.parent

        np.save(base_path / "x_data.npy", context.X)
        np.save(base_path / "y_data.npy", context.y)

        return context
