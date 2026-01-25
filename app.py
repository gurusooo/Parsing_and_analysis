from pathlib import Path
import sys

from pipeline.context import PipelineContext
from pipeline.handlers import build_pipeline


def main() -> None:
    if len(sys.argv) != 2:
        raise RuntimeError("Usage: python app.py path/to/hh.csv")

    csv_path = Path(sys.argv[1]).resolve()
    if not csv_path.exists():
        raise FileNotFoundError(csv_path)

    context = PipelineContext(source_path=csv_path)
    pipeline = build_pipeline()
    pipeline.handle(context)


if __name__ == "__main__":
    main()
